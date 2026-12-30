from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.auth import LoginRequest, RefreshRequest, Token
from app.schemas.shared import ApiResponse, api_response
from app.services.auth_service import authenticate_admin, get_admin_from_token, issue_tokens

router = APIRouter(prefix="/auth")


@router.post("/login", response_model=ApiResponse[Token])
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = authenticate_admin(db, payload.email, payload.password)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return api_response(issue_tokens(user))


@router.post("/refresh", response_model=ApiResponse[Token])
def refresh_token(payload: RefreshRequest, db: Session = Depends(get_db)):
    user = get_admin_from_token(db, payload.refresh_token, "refresh")
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return api_response(issue_tokens(user))


@router.post("/logout")
def logout():
    """Tokens are stateless, so the client logs out by deleting them."""
    return api_response({"message": "logged out"})
