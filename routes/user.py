"""HTTP endpoints for Google sign-in and the current user."""

import secrets

import httpx
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from crud.user import get_or_create_google_user
from database import get_db
from models.users import User
from schemas.user import TokenOut, UserOut
from security.jwt import create_access_token, get_current_user
from services import google_sso


router = APIRouter()


@router.get("/auth/google/login")
def google_login():
    state = secrets.token_urlsafe(32)
    response = RedirectResponse(google_sso.build_login_url(state))
    response.set_cookie(
        key="oauth_state",
        value=state,
        max_age=600,
        httponly=True,
        samesite="lax",
    )
    return response


@router.get("/auth/google/callback", response_model=TokenOut)
async def google_callback(
    request: Request,
    code: str | None = None,
    state: str | None = None,
    error: str | None = None,
    db: Session = Depends(get_db),
):
    if error:
        raise HTTPException(status_code=400, detail=f"Google login failed: {error}")
    if not code or not state:
        raise HTTPException(status_code=400, detail="Missing code or state")

    saved_state = request.cookies.get("oauth_state")
    if not saved_state or not secrets.compare_digest(saved_state, state):
        raise HTTPException(status_code=400, detail="Invalid state")

    try:
        token_data = await google_sso.exchange_code_for_token(code)
        google_profile = await google_sso.get_user_info(token_data["access_token"])
    except httpx.HTTPError:
        raise HTTPException(status_code=400, detail="Could not verify with Google")

    if not google_profile.get("email_verified"):
        raise HTTPException(status_code=400, detail="Google email is not verified")

    user = get_or_create_google_user(db, google_profile)
    access_token = create_access_token(user.id)
    return TokenOut(access_token=access_token, user=UserOut.model_validate(user))


@router.get("/me", response_model=UserOut)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user
