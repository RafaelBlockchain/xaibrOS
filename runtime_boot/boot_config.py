# xaibrOS/runtime_boot/boot_config.py

from __future__ import annotations

from pydantic import BaseModel, Field


class BootModuleConfig(BaseModel):
    name: str
    enabled: bool = True
    order: int = 100
    required: bool = True
    dependencies: list[str] = Field(default_factory=list)
    metadata: dict[str, str] = Field(default_factory=dict)


class BootConfig(BaseModel):
    modules: list[BootModuleConfig] = Field(default_factory=list)
    parallel_boot: bool = False
    fail_fast: bool = True
