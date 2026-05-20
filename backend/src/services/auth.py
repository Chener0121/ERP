from src.models.user import User
from src.schemas.auth import TokenResponse
from src.utils.security import create_access_token, create_refresh_token


class AuthService:
    @staticmethod
    def create_tokens(user: User) -> TokenResponse:
        data = {"sub": str(user.id), "role": user.role}
        return TokenResponse(
            access_token=create_access_token(data),
            refresh_token=create_refresh_token(data),
        )
