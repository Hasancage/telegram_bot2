from pydantic import Field

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    BOT_TOKEN: str = Field()
    POSTGRES_USER: str = Field()
    POSTGRES_PASSWORD: str = Field()
    POSTGRES_DATABASE: str = Field()
    POSTGRES_HOST: str = Field()
    POSTGRES_PORT: int = Field()
    SUPER_ADMIN: int = Field()

    @property
    def postgresql_url(self):
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DATABASE}"

    class Config:
        env_file = ".env"


settings = Settings()
