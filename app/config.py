import os


class Settings:
    # URL de conexión configurada para el entorno local de XAMPP/Laragon por defecto
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root:@localhost:3306/ecomarket_db"
    )


settings = Settings()
