from logging.config import fileConfig
import os
import sys
from pathlib import Path

from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
from dotenv import load_dotenv

# Mengatur lokasi folder backend
BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(BASE_DIR))

# Membaca konfigurasi database dari .env
load_dotenv(BASE_DIR / ".env")

# Menghubungkan model database
from app.database import Base
from app import models

# Konfigurasi Alembic
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata tabel untuk migrasi otomatis
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Menjalankan migrasi dalam mode offline."""

    url = os.getenv("DATABASE_URL")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Menjalankan migrasi dalam mode online."""

    database_url = os.getenv("DATABASE_URL")

    config.set_main_option(
        "sqlalchemy.url",
        database_url.replace("%", "%%")
    )

    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()