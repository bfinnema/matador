from felter.gade import Gade
from felter.bryggeri import Bryggeri
from felter.faengsel import Faengsel
from felter.faengsles import Faengsles
from felter.helle import Helle
from felter.lykken import Lykken
from felter.rederi import Rederi
from felter.skat import Skat
from felter.start import Start
from gruppe import Gruppe

typeTranslate = {
    "Housing": "Gade",
    "Shipping": "Rederi",
    "Brewery": "Bryggeri",
    "Breweri": "Bryggeri",
    "Start": "Start",
    "TryYourLuck": "Lykken",
    "Tax": "Skat",
    "Prison": "Faengsel",
    "Parking": "Helle",
    "Imprisoned": "Faengsles"
}

def initierGrupper(groups, banken, spillere):
    grupper = []
    for group in groups:
        ejer = banken
        ejerAfTo = banken
        ejerAfEn = banken
        for spiller in spillere:
            if spiller.navn == group["owner"]:
                ejer = spiller
            if spiller.navn == group["ownerOfTwo"]:
                ejerAfTo = spiller
            if spiller.navn == group["ownerOfOne"]:
                ejerAfEn = spiller
        gruppe = Gruppe(ejer)
        gruppe.navn = group["groupName"]
        gruppe.nummer = group["groupNumber"]
        gruppe.gruppeType = group["groupType"]
        gruppe.ejerTo = group["ownsTwo"]
        gruppe.ejerAfTo = ejerAfTo
        gruppe.ejerAfEn = ejerAfEn
        gruppe.alleSolgt = group["allSold"]
        # gruppe deltagere skal også komme fra db !!!
        grupper.append(gruppe)
    return grupper

def initierFelter(fields, grupper, banken, spillere):
    felter = []
    for field in fields:
        if field["fieldType"] in ("Housing", "Shipping", "Brewery", "Breweri"):
            ejer = banken
            for spiller in spillere:
                if spiller.navn == field["owner"]:
                    ejer = spiller
            for gruppe in grupper:
                if gruppe.nummer == field["group"]:
                    gruppen = gruppe
                    
            lejerater = [field["rentScheme"]["base"], field["rentScheme"]["one"], field["rentScheme"]["two"], field["rentScheme"]["three"], field["rentScheme"]["four"], field["rentScheme"]["five"]]
            if field["fieldType"] in ("Housing"):
                felt = Gade(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]], field["price"], lejerater, ejer, gruppen, field["priceOfHouse"])
                felt.antalHuse = field["numHouses"]
                felt.pantsat = field["pledged"]
            elif field["fieldType"] in ("Shipping"):
                felt = Rederi(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]], field["price"], lejerater, ejer, gruppen)
                felt.pantsat = field["pledged"]
            elif field["fieldType"] in ("Brewery", "Breweri"):
                felt = Bryggeri(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]], field["price"], lejerater, ejer, gruppen)
                felt.pantsat = field["pledged"]
            else:
                print("Wrong fieldtype")
            gruppen.deltagere.append(felt)
        else:
            if field["fieldType"] in ("Start"):
                felt = Start(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]], field["startSubsidy"])
            elif field["fieldType"] in ("TryYourLuck"):
                felt = Lykken(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]])
            elif field["fieldType"] in ("Tax"):
                felt = Skat(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]], field["taxPercent"], field["maxTax"])
            elif field["fieldType"] in ("Prison"):
                felt = Faengsel(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]], field["guarantee"])
            elif field["fieldType"] in ("Parking"):
                felt = Helle(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]], field["gain"])
            elif field["fieldType"] in ("Imprisoned"):
                felt = Faengsles(field["fieldName"],field["color"], field["fontColor"], typeTranslate[field["fieldType"]])
            else:
                print("Wrong fieldtype")
        felter.append(felt)
    return grupper, felter
