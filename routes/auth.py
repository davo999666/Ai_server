from fastapi import APIRouter, HTTPException, Response
from dotenv import load_dotenv
import os

from auth.jwt import create_token, TOKEN_EXPIRES_MIN
from type.schemas import LoginReq, LoginRes

load_dotenv()  # load .env file

router = APIRouter()

PASSWORD = os.getenv("PASSWORD")
if not PASSWORD:
    raise RuntimeError("Missing DEMO_PASSWORD in .env")


@router.post("/auth")
def auth(req: LoginReq, response: Response):
    if req.password != PASSWORD:
        raise HTTPException(status_code=401, detail="Wrong password.")

    token = create_token("authorized_user")

    # Set token in HTTP-only cookie
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,  # Prevent JS access (security)
        secure=True,  # Only over HTTPS (set False in local dev if needed)
        samesite="none",
        path="/",
    )

    return {
        "message": "Authentication successful"
    }
