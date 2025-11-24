import httpx
import jwt
from jwt import PyJWKClient
from fastapi import HTTPException, status, Depends
from core.config import settings

jwks_client = PyJWKClient(settings.PROPEL_AUTH_JWKS_URL)


async def verify_token(token: str):
    try:
        signing_key = jwks_client.get_signing_key_from_jwt(token)
        payload = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            audience=settings.PROPEL_AUTH_AUDIENCE,
        )
        return payload

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

async def get_current_user(authorization: str = Depends(lambda: None)):
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Authorization header missing"
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(401, detail="Invalid token format")

    token = authorization.split(" ")[1]
    payload = await verify_token(token)
    return payload
