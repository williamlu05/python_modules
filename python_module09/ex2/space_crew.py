from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True

    def display(self) -> None:
        print(f"- {self.name} ({self.rank.value}) - {self.specialization}")


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime = Field(default_factory=datetime.now)
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def check_rules(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Wrong ID structure")

        leader = False
        for member in self.crew:
            if member.rank in (Rank.COMMANDER, Rank.CAPTAIN):
                leader = True
        if not leader:
            raise ValueError("No leader in crew for space mission")

        if self.duration_days > 365:
            experienced = 0
            for member in self.crew:
                if member.years_experience >= 5:
                    experienced += 1
            if (experienced / len(self.crew)) < 0.5:
                raise ValueError("Not enough experienced member for mission")

        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members are not active")

        return self

    def display(self) -> None:
        print(f"Mission: {self.mission_name}")
        print(f"ID: {self.mission_id}")
        print(f"Destination: {self.destination}")
        print(f"Duration: {self.duration_days} days")
        print(f"Budget: ${self.budget_millions}M")
        print(f"Crew size: {len(self.crew)}")
        print("Crew members:")
        for member in self.crew:
            member.display()


def main() -> None:
    print("Space Mission Crew Validation")
    print("=============================")
    print("Valid mission created:")
    mission = SpaceMission(
        mission_id="M2024_MARS",
        mission_name="Mars Colony Establishment",
        destination="Mars",
        duration_days=900,
        budget_millions=2500,
        crew=[
            CrewMember(member_id="CM001", name="Papi1",
                       rank=Rank.COMMANDER, age=45,
                       specialization="Mission Command",
                       years_experience=20),
            CrewMember(member_id="CM002", name="Papi2",
                       rank=Rank.LIEUTENANT, age=36,
                       specialization="Navigation",
                       years_experience=10),
            CrewMember(member_id="CM003", name="Papi3",
                       rank=Rank.OFFICER, age=29,
                       specialization="Engineering",
                       years_experience=4),
        ],
    )
    mission.display()
    print("=============================")
    try:
        mission2 = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            duration_days=900,
            budget_millions=2500,
            crew=[
                CrewMember(member_id="CM001", name="Papi1",
                           rank=Rank.LIEUTENANT, age=45,
                           specialization="Mission Command",
                           years_experience=20),
                CrewMember(member_id="CM002", name="Papi2",
                           rank=Rank.LIEUTENANT, age=36,
                           specialization="Navigation",
                           years_experience=10),
                CrewMember(member_id="CM003", name="Papi3",
                           rank=Rank.OFFICER, age=29,
                           specialization="Engineering",
                           years_experience=4),
            ],
        )
        mission2.display()
    except ValidationError as e:
        print(f"Expected validation error: \n{e}")


if __name__ == "__main__":
    main()
