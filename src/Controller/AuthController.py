from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.Controller.AuthDependencies import get_current_user
from src.Entities.User import User
from src.Requests.AuthRequest import (
    AccessTokenResponse,
    LoginRequest,
    RegisterRequest,
    UserProfile,
)
from src.Services.AuthService import (
    UserAlreadyExistsError,
    authenticate_user,
    register_user,
)
from src.Services.Cryptograph.JWTService import create_access_token
from src.core.database import get_session

router = APIRouter(prefix="/auth", tags=["Authentication"])
profile_router = APIRouter(tags=["Authentication"])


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


@router.post("/login", response_model=AccessTokenResponse)
def login(
    request: LoginRequest,
    session: Session = Depends(get_session),
) -> AccessTokenResponse:
    user = authenticate_user(
        session,
        request.username,
        request.password.get_secret_value(),
    )
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return AccessTokenResponse(
        access_token=create_access_token(user.username, user.role)
    )


@profile_router.get("/me", response_model=UserProfile)
def profile(
    current_user: dict = Depends(get_current_user),
) -> UserProfile:
    return UserProfile(
        username=str(current_user["sub"]),
        role=str(current_user["role"]),
    )
