from fastapi import APIRouter
from datetime import timedelta
from pydantic import BaseModel
from app.core.config import settings
from app.core.auth import create_access_token

router = APIRouter()


class TokenRequest(BaseModel):
    username: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str


@router.post("/token", response_model=TokenResponse, summary="Get access token (Mock)")
def login(token_request: TokenRequest):
    """
    Mock authentication endpoint for demonstration purposes.
    
    In production, this would verify credentials against a user database.
    For this demo, any username will generate a valid JWT token.
    
    Use the returned token in the Authorization header as: Bearer <token>
    """
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": token_request.username},
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}