import secrets

import httpx
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

import models   # noqa: F401  (makes sure tables are registered)
from database import Base, engine, get_db
from models.user import User
from schemas.user import TokenOut, UserOut
from security.jwt import create_access_token, get_current_user
from services import google_sso

# Create the tables if they don't exist yet
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Google SSO for my app")


@app.get("/")
def home():
    return {"message": "Go to /auth/google/login to sign in"}


# ---------- STEP 1: send the user to Google ----------
@app.get("/auth/google/login")
def google_login():
    state = secrets.token_urlsafe(32)
    url = google_sso.build_login_url(state)

    response = RedirectResponse(url)
    # Remember the state in a cookie so we can check it when Google sends the user back
    response.set_cookie(
        key="oauth_state",
        value=state,
        max_age=600,        # 10 minutes
        httponly=True,      # JavaScript can't read it
        samesite="lax",
    )
    return response


# ---------- STEP 2: Google sends the user back here ----------
@app.get("/auth/google/callback", response_model=TokenOut)
async def google_callback(
    request: Request,
    code: str | None = None,
    state: str | None = None,
    error: str | None = None,
    db: Session = Depends(get_db),
):
    # 1. Did the user press "Cancel" on Google's page?
    if error:
        raise HTTPException(status_code=400, detail=f"Google login failed: {error}")
    if not code or not state:
        raise HTTPException(status_code=400, detail="Missing code or state")

    # 2. Check the state matches what we saved (protects against CSRF)
    saved_state = request.cookies.get("oauth_state")
    if not saved_state or not secrets.compare_digest(saved_state, state):
        raise HTTPException(status_code=400, detail="Invalid state")

    # 3. Trade the code for Google's access token, then get the user's info
    try:
        token_data = await google_sso.exchange_code_for_token(code)
        google_user = await google_sso.get_user_info(token_data["access_token"])
    except httpx.HTTPError:
        raise HTTPException(status_code=400, detail="Could not verify with Google")

    # 4. Make sure Google verified this email
    if not google_user.get("email_verified"):
        raise HTTPException(status_code=400, detail="Google email is not verified")

    # 5. Find the user in our database, or create them
    google_id = google_user["sub"]
    user = db.scalar(select(User).where(User.google_id == google_id))

    if user is None:
        user = User(
            google_id=google_id,
            email=google_user["email"],
            name=google_user.get("name"),
            picture=google_user.get("picture"),
        )
        db.add(user)
    else:
        # Keep their profile fresh
        user.name = google_user.get("name")
        user.picture = google_user.get("picture")

    db.commit()
    db.refresh(user)

    # 6. Create OUR OWN token and give it to the user
    access_token = create_access_token(user.id)
    return TokenOut(access_token=access_token, user=UserOut.model_validate(user))


# ---------- A protected route ----------
@app.get("/me", response_model=UserOut)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user