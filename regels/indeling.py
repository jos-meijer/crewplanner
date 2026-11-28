KAN_INGEDEELD_WORDEN = "Kan ingedeeld worden"
KAN_NIET = "Kan niet"
ONVOLDOENDE_INFORMATIE = "Onvoldoende informatie"


def beoordeel(vrijwilliger, dienst):
    if dienst.status == "vol":
        return KAN_NIET, "De dienst is al vol"
    if dienst.ehbo_nodig and not vrijwilliger.heeft_ehbo:
        return KAN_NIET, "Voor deze dienst heb je een EHBO-diploma nodig"
    if vrijwilliger.leeftijd is None:
        return ONVOLDOENDE_INFORMATIE, "De leeftijd ontbreekt"
    if vrijwilliger.leeftijd < dienst.minimale_leeftijd:
        return KAN_NIET, f"Voor deze dienst moet je minstens {dienst.minimale_leeftijd} zijn"
    return KAN_INGEDEELD_WORDEN, "Voldoet aan alle voorwaarden"
