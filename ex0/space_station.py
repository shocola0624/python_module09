#!/usr/bin/env python3

from datetime import datetime
from typing import Optional
try:
    from pydantic import BaseModel, Field, ValidationError
except ImportError as e:
    print(e)
    print("Usage:")
    print(" - python -m venv [name]")
    print(" - source [name]/bin/activate")
    print(" - pip install pydantic")
    exit()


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
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(
        None,
        max_length=200
    )

    def show_info(self) -> None:
        print("Valid station created:")
        print(f"ID: {self.station_id}")
        print(f"Name: {self.name}")
        print(f"Crew: {self.crew_size} people")
        print(f"Power: {self.power_level}%")
        print(f"Oxygen: {self.oxygen_level}%")
        if self.is_operational:
            print("Status: Operational")
        else:
            print("Status: Non-operational")


def main() -> None:
    print("Space Station Data Validation")

    print("========================================")
    valid_station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance="2026-02-23T10:00:00",
        is_operational=True
    )
    valid_station.show_info()
    print()

    print("========================================")
    try:
        invalid_station = SpaceStation(
            station_id="ISS002",
            name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2026-02-23T10:00:00",
            is_operational=True
        )
        invalid_station.show_info()
    except ValidationError as e:
        print("Expected validation error:")
        print(next(err["msg"] for err in e.errors()))


if __name__ == "__main__":
    main()
