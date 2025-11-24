from fastapi import APIRouter, Depends, HTTPException
from auth.Propelauth import PropelAuthService
from schema.user_schema import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

def get_auth_service():
    return PropelAuthService()

@router.post("/", response_model=UserResponse)
async def create_user(
    body: UserCreate,
    service: PropelAuthService = Depends(get_auth_service)
):
    try:
        user = await service.create_user({
            "email": body.email,
            "username": body.username,
            "full_name": body.fullname
        })
        return user
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str,
    service: PropelAuthService = Depends(get_auth_service)
):
    try:
        return await service.get_user(user_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail="User not found")

@router.patch("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: str,
    body: UserUpdate,
    service: PropelAuthService = Depends(get_auth_service)
):
    try:
        return await service.update_user(user_id, body.dict(exclude_unset=True))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{user_id}")
async def delete_user(
    user_id: str,
    service: PropelAuthService = Depends(get_auth_service)
):
    try:
        await service.delete_user(user_id)
        return {"message": "User deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
