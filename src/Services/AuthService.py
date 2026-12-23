import bcrypt
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from src.Entities.User import User


class UserAlreadyExistsError(ValueError):
    pass


def register_user(session: Session, username: str, password: str) -> User:
    if session.exec(select(User).where(User.username == username)).first():
        raise UserAlreadyExistsError("Username is already registered.")

    password_bytes = password.encode("utf-8")
    if len(password_bytes) > 72:
        raise ValueError("Password must not exceed 72 UTF-8 bytes.")

    user = User(
        username=username,
        password_hash=bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode(
            "ascii"
        ),
    )
    session.add(user)
    try:
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise UserAlreadyExistsError("Username is already registered.") from exc
    session.refresh(user)
    return user


def authenticate_user(
    session: Session, username: str, password: str
) -> User | None:
    user = session.exec(select(User).where(User.username == username)).first()
    password_bytes = password.encode("utf-8")
    if user is None or len(password_bytes) > 72:
        return None
    if not bcrypt.checkpw(password_bytes, user.password_hash.encode("ascii")):
        return None
    return user
