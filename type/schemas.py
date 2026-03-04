from pydantic import BaseModel


class GenReq(BaseModel):
    prompt: str
    model: str = "deepseek-r1:latest"   # ✅ default model
    max_tokens: int = 200
    temperature: float = 0.5


class LoginReq(BaseModel):
    password: str


class LoginRes(BaseModel):
    access_token: str
