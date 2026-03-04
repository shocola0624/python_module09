#!/usr/bin/env python3

from datetime import datetime
from typing import Optional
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


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(
        min_length=5,
        max_length=15
    )
    timestamp: datetime
    location: str = Field(
        min_length=3,
        max_length=100
    )
    contact_type: ContactType
    signal_strength: float = Field(
        ge=0.0,
        le=10.0
    )
    duration_minutes: int = Field(
        ge=1,
        le=1440
    )
    witness_count: int = Field(
        ge=1,
        le=100
    )
    message_received: Optional[str] = Field(
        None,
        max_length=500
    )
    is_verified: bool = False

    @model_validator(mode="after")
    def validate(self) -> 'AlienContact':
        # Contact ID must start with "AC" (Alien Contact)
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        CT = ContactType

        # Physical contact reports must be verified
        if self.contact_type == CT.physical and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")

        # Telepathic contact requires at least 3 witnesses
        if self.contact_type == CT.telepathic and self.witness_count < 3:
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )

        # Strong signals (> 7.0) should include received messages
        if self.signal_strength > 7 and not self.message_received:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages"
            )

        return self

    def show_info(self) -> None:
        print("Valid contact report:")
        print(f"ID: {self.contact_id}")
        print(f"Type: {self.contact_type}")
        print(f"Location: {self.location}")
        print(f"Signal: {self.signal_strength}/10")
        print(f"Duration: {self.duration_minutes} minutes")
        print(f"Witnesses: {self.witness_count}")
        if self.message_received:
            print(f"Message: {self.message_received}")


def main() -> None:
    print("Alien Contact Log Validation")

    print("========================================")
    valid_contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp="2024-02-23",
        location="Area 51, Nevada",
        contact_type=ContactType.radio,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received='Greetings from Zeta Reticuli'
    )
    valid_contact.show_info()
    print()

    print("========================================")
    try:
        invalid_contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp="2024-02-23",
            location="Area 51, Nevada",
            contact_type=ContactType.telepathic,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=1,
            message_received='Greetings from Zeta Reticuli'
        )
        invalid_contact.show_info()
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0].get("msg"))


if __name__ == "__main__":
    main()
