from typing import Dict, Any
import httpx
from core.config import settings

class PropelAuthService:
    def __init__(self) -> None:
        self.base_url = f"{settings.PROPEL_AUTH_URL}/api"
        self.api_key = settings.PROPEL_AUTH_KEY

    async def create_user(self, details: Dict[str, Any]) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            res = await client.post(
                f"{self.base_url}/users",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json=details
            )
            res.raise_for_status()
            return res.json()

    async def get_user(self, user_id: str) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            res = await client.get(
                f"{self.base_url}/users/{user_id}",
                headers={"Authorization": f"Bearer {self.api_key}"},
            )
            res.raise_for_status()
            return res.json()

    async def update_user(self, user_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            res = await client.patch(
                f"{self.base_url}/users/{user_id}",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json=data,
            )
            res.raise_for_status()
            return res.json()

    async def delete_user(self, user_id: str) -> None:
        async with httpx.AsyncClient() as client:
            res = await client.delete(
                f"{self.base_url}/users/{user_id}",
                headers={"Authorization": f"Bearer {self.api_key}"},
            )
            res.raise_for_status()
