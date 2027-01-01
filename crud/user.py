"""Database operations for users."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.users import User


def get_or_create_google_user(db: Session, google_profile: dict) -> User:
    """Find a Google account in our database, or create/update its profile."""
    google_id = google_profile["sub"]
    user = db.scalar(select(User).where(User.google_id == google_id))

    if user is None:
        user = User(
            google_id=google_id,
            email=google_profile["email"],
            name=google_profile.get("name") or google_profile["email"],
        )
        db.add(user)
    else:
        user.name = google_profile.get("name") or google_profile["email"]

    db.commit()
    db.refresh(user)
    return user
