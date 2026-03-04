#!/usr/bin/env python3

from datetime import datetime
from typing import List
from enum import Enum
try:
    from pydantic import BaseModel, Field, model_validator, ValidationError
except ImportError as e:
    print(e)
    print("Usage:")
    print(" - python -m venv [name]")
    print(" - source [name]/bin/activate")
    print(" - pip install pydantic")
    exit()


class Rank(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(
        min_length=3,
        max_length=10
    )
    name: str = Field(
        min_length=2,
        max_length=50
    )
    rank: Rank
    age: int = Field(
        ge=18,
        le=80
    )
    specialization: str = Field(
        min_length=3,
        max_length=30
    )
    years_experience: int = Field(
        ge=0,
        le=50
    )
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(
        min_length=5,
        max_length=15
    )
    mission_name: str = Field(
        min_length=3,
        max_length=300
    )
    destination: str = Field(
        min_length=3,
        max_length=50
    )
    launch_date: datetime
    duration_days: int = Field(
        ge=1,
        le=3650
    )
    crew: List[CrewMember] = Field(
        min_length=1,
        max_length=12
    )
    mission_status: str = "planned"
    budget_millions: float = Field(
        ge=1.0,
        le=10000.0
    )

    @model_validator(mode="after")
    def validate(self) -> 'SpaceMission':
        # Mission ID must start with "M"
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        # Must have at least one Commander or Captain
        if not [
            c for c in self.crew
            if c.rank == Rank.commander or c.rank == Rank.captain
        ]:
            raise ValueError("Must have at least one Commander or Captain")

        # Long missions (> 365 days) need 50% experienced crew (5+ years)
        if (
            self.duration_days > 365
            and len([c for c in self.crew if c.years_experience >= 5]) * 2 <
            len(self.crew)
        ):
            raise ValueError(
                "Long missions (> 365 days) need"
                "50% experienced crew (5+ years)"
            )

        # All crew members must be active
        if [c for c in self.crew if c.is_active is False]:
            raise ValueError("All crew members must be active")

        return self

    def show_info(self) -> None:
        print("Valid mission created:")
        print(f"Mission: {self.mission_name}")
        print(f"ID: {self.mission_id}")
        print(f"Destination: {self.destination}")
        print(f"Duration: {self.duration_days} days")
        print(f"Budget: ${self.budget_millions}M")
        print(f"Crew size: {len(self.crew)}")
        if self.crew:
            print("Crew members:")
            for c in self.crew:
                print(f"- {c.name} ({c.rank.value}) - {c.specialization}")


def main() -> None:
    print("Space Mission Crew Validation")

    print("========================================")
    Sarah = CrewMember(
        member_id="001",
        name="Sarah Connor",
        rank=Rank.commander,
        age=40,
        specialization="Mission Command",
        years_experience=6,
        is_active=True
    )
    John = CrewMember(
        member_id="002",
        name=" John Smith",
        rank=Rank.lieutenant,
        age=40,
        specialization="Navigation",
        years_experience=6,
        is_active=True
    )
    Alice = CrewMember(
        member_id="003",
        name="Alice Johnson",
        rank=Rank.officer,
        age=40,
        specialization="Engineering",
        years_experience=6,
        is_active=True
    )
    valid_mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        launch_date="2024-02-23",
        duration_days="900",
        crew=[Sarah, John, Alice],
        mission_status="planned",
        budget_millions=2500
    )
    valid_mission.show_info()
    print()

    print("========================================")
    try:
        invalid_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2024-02-23",
            duration_days="900",
            crew=[John, Alice],
            mission_status="planned",
            budget_millions=2500
        )
        invalid_mission.show_info()
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0].get("msg"))


if __name__ == "__main__":
    main()
