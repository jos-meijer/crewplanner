from dataclasses import dataclass


@dataclass
class Dienst:
    naam: str
    minimale_leeftijd: int
    ehbo_nodig: bool
    status: str


DIENSTEN = [
    Dienst("Opbouw donderdag", 16, False, "open"),
    Dienst("Bar vrijdagavond", 18, False, "open"),
    Dienst("Kassa zaterdag", 16, False, "open"),
    Dienst("EHBO-post zaterdag", 18, True, "open"),
    Dienst("Afbouw zondag", 16, False, "vol"),
]
