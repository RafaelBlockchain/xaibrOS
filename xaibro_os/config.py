# xaibrOS/xaibro_os/config.py

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class XAibrOSSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="XAIBROS_",
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "xaibrOS"
    environment: Literal["development", "staging", "production"] = "development"
    debug: bool = True
    version: str = "0.1.0"

    base_dir: Path = Field(default_factory=lambda: Path(__file__).resolve().parents[1])
    data_dir: Path = Field(default_factory=lambda: Path("data"))
    logs_dir: Path = Field(default_factory=lambda: Path("logs"))
    temp_dir: Path = Field(default_factory=lambda: Path("tmp"))

    host: str = "0.0.0.0"
    port: int = 8080

    event_bus_buffer_size: int = 10000
    state_store_namespace: str = "xaibros"
    default_timeout_seconds: float = 30.0

    enable_voice_interface: bool = True
    enable_streaming_asr: bool = True
    enable_streaming_tts: bool = True
    enable_memory_system: bool = True
    enable_reasoning: bool = True
    enable_observability: bool = True

    log_level: Literal["CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"] = "INFO"

    secret_key: str = "change-me"
    allowed_origins: list[str] = ["*"]

    def ensure_directories(self) -> None:
        for directory in (self.data_dir, self.logs_dir, self.temp_dir):
            directory.mkdir(parents=True, exist_ok=True)


@lru_cache(maxsize=1)
def get_settings() -> XAibrOSSettings:
    settings = XAibrOSSettings()
    settings.ensure_directories()
    return settings
