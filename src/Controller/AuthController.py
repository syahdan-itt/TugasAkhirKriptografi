from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.Entities.User import User
from src.Requests.AuthRequest import RegisterRequest
from src.Services.AuthService import UserAlreadyExistsError, register_user
from src.core.database import get_session

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=User,
    response_model_exclude={"password_hash"},
)
def register(
    request: RegisterRequest,
    session: Session = Depends(get_session),
) -> User:
    try:
        return register_user(
            session,
            request.username,
            request.password.get_secret_value(),
        )
    except UserAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username is already registered.",
        ) from exc
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc
