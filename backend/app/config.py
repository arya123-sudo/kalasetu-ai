import os
class Settings:
    app_name=os.getenv("APP_NAME","KalaSetu AI Backend")
    environment=os.getenv("ENVIRONMENT","development")
    cors_origins=[o.strip() for o in os.getenv("CORS_ORIGINS","https://arya123-sudo.github.io,http://localhost:8000,http://127.0.0.1:8000").split(",") if o.strip()]
settings=Settings()
