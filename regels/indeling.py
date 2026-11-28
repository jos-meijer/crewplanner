KAN_INGEDEELD_WORDEN = "Kan ingedeeld worden"
KAN_NIET = "Kan niet"
ONVOLDOENDE_INFORMATIE = "Onvoldoende informatie"

REGELS = [
    "Een volle dienst kan niemand meer bij",
    "Voor een EHBO-dienst heb je een EHBO-diploma nodig",
    "Als de leeftijd onbekend is, is er onvoldoende informatie",
    "Elke dienst heeft een minimale leeftijd",
]


def beoordeel(vrijwilliger, dienst):
    if dienst.status == "vol":
        return KAN_NIET, "De dienst is al vol"
    if dienst.ehbo_nodig and not vrijwilliger.heeft_ehbo:
        return KAN_NIET, "Voor deze dienst heb je een EHBO-diploma nodig"
    if vrijwilliger.leeftijd is None:
        return ONVOLDOENDE_INFORMATIE, "De leeftijd ontbreekt"
    if vrijwilliger.leeftijd < dienst.minimale_leeftijd:
        return KAN_NIET, f"Voor deze dienst moet je minstens {dienst.minimale_leeftijd} zijn"
    return KAN_INGEDEELD_WORDEN, "De vrijwilliger voldoet aan alle voorwaarden"


def indeling(dienst, vrijwilligers):
    resultaten = []
    for vrijwilliger in vrijwilligers:
        uitkomst, reden = beoordeel(vrijwilliger, dienst)
        resultaten.append({"vrijwilliger": vrijwilliger, "uitkomst": uitkomst, "reden": reden})
    return resultaten


def telling(dienst, vrijwilligers):
    aantallen = {KAN_INGEDEELD_WORDEN: 0, ONVOLDOENDE_INFORMATIE: 0, KAN_NIET: 0}
    for resultaat in indeling(dienst, vrijwilligers):
        aantallen[resultaat["uitkomst"]] += 1
    return aantallen


def aantal_dat_kan(dienst, vrijwilligers):
    return telling(dienst, vrijwilligers)[KAN_INGEDEELD_WORDEN]
