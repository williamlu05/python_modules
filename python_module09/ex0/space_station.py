from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime = Field(default_factory=datetime.now)
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)

    def display(self) -> None:
        status = "Operational" if self.is_operational else "Not operational"
        print(f"ID: {self.station_id}")
        print(f"Name: {self.name}")
        print(f"Crew: {self.crew_size} people")
        print(f"Power: {self.power_level}%")
        print(f"Oxygen: {self.oxygen_level}%")
        print(f"Status: {status}")


def main() -> None:
    print("Space Station Data Validation")
    print("=============================")
    station = SpaceStation(station_id="ISS001",
                           name="International Space Station",
                           crew_size=6,
                           power_level=85.5,
                           oxygen_level=92.3,
                           )
    print("Valid station created:")
    station.display()
    print("=============================")
    try:
        station2 = SpaceStation(station_id="Papi",
                                name="HolaPapi",
                                crew_size=100,
                                power_level=90.0,
                                oxygen_level=15.4
                                )
        station2.display()
    except ValidationError as e:
        print(f"Expected validation error: \n{e}")


if __name__ == "__main__":
    main()
