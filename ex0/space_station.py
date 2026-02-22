#!/usr/bin/env python3

from datetime import datetime
from typing import Optional
try:
    from Pydantic import BaseModel, Field, model_validator
except ImportError as e:
    print(e)
    print("Usage:")
    print("python -m venv [name]")
    print("source [name]/bin/activate")


class SpaceStation(BaseModel):
    station_id: str = Field(
        min_length=3,
        max_length=10
    )
    name: str = Field(
        min_length=1,
        max_length=50
    )
    crew_size: int = Field(
        ge=1,
        le=20
    )
    power_level: float = Field(
        ge=0.0,
        le=100.0
    )
    oxygen_level: float = Field(
        ge=0.0,
        le=100.0
    )
    last_maintenance = datetime
    is_operational: bool = True
    notes: Optional[str] = Field(
        max_length=200
    )


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")


if __name__ == "__main__":
    main()
