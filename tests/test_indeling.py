from models import Vrijwilliger
from regels.diensten import Dienst
from regels.indeling import aantal_dat_kan, beoordeel, telling

BARDIENST = Dienst("Bar vrijdagavond", 18, False, "open")
EHBO_POST = Dienst("EHBO-post zaterdag", 18, True, "open")


def vrijwilliger(leeftijd, heeft_ehbo=False):
    return Vrijwilliger(naam="Sanne", email="sanne@voorbeeld.nl", team="bar", leeftijd=leeftijd, heeft_ehbo=heeft_ehbo)


def test_volwassene_kan_bardienst_draaien():
    uitkomst, reden = beoordeel(vrijwilliger(22), BARDIENST)
    assert uitkomst == "Kan ingedeeld worden"


def test_achttienjarige_kan_bardienst_draaien():
    uitkomst, reden = beoordeel(vrijwilliger(18), BARDIENST)
    assert uitkomst == "Kan ingedeeld worden"


def test_zeventienjarige_kan_geen_bardienst_draaien():
    uitkomst, reden = beoordeel(vrijwilliger(17), BARDIENST)
    assert uitkomst == "Kan niet"
    assert "18" in reden


def test_zonder_leeftijd_is_er_onvoldoende_informatie():
    uitkomst, reden = beoordeel(vrijwilliger(None), BARDIENST)
    assert uitkomst == "Onvoldoende informatie"
    assert "leeftijd" in reden


def test_zonder_ehbo_diploma_geen_ehbo_post():
    uitkomst, reden = beoordeel(vrijwilliger(30), EHBO_POST)
    assert uitkomst == "Kan niet"
    assert "EHBO" in reden


def test_met_ehbo_diploma_wel_ehbo_post():
    uitkomst, reden = beoordeel(vrijwilliger(30, heeft_ehbo=True), EHBO_POST)
    assert uitkomst == "Kan ingedeeld worden"


def test_volle_dienst_kan_niet():
    volle_dienst = Dienst("Afbouw zondag", 16, False, "vol")
    uitkomst, reden = beoordeel(vrijwilliger(30), volle_dienst)
    assert uitkomst == "Kan niet"
    assert "vol" in reden


def test_aantal_dat_de_bardienst_kan_draaien():
    vrijwilligers = [vrijwilliger(22), vrijwilliger(17), vrijwilliger(None)]
    assert aantal_dat_kan(BARDIENST, vrijwilligers) == 1


def test_volle_dienst_gaat_voor_ontbrekend_ehbo_diploma():
    volle_ehbo_post = Dienst("EHBO-post zondag", 18, True, "vol")
    uitkomst, reden = beoordeel(vrijwilliger(30), volle_ehbo_post)
    assert uitkomst == "Kan niet"
    assert "vol" in reden


def test_ontbrekend_ehbo_diploma_gaat_voor_onbekende_leeftijd():
    uitkomst, reden = beoordeel(vrijwilliger(None), EHBO_POST)
    assert uitkomst == "Kan niet"
    assert "EHBO" in reden


def test_telling_per_uitkomst():
    vrijwilligers = [vrijwilliger(22), vrijwilliger(30), vrijwilliger(17), vrijwilliger(None)]
    assert telling(BARDIENST, vrijwilligers) == {
        "Kan ingedeeld worden": 2,
        "Onvoldoende informatie": 1,
        "Kan niet": 1,
    }
