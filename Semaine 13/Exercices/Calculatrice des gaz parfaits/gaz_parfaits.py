class ValeurPhysiqueInvalide(Exception):
    print("La valeur nest pas physiquement possible")

def convertir_en_kelvin(valeur: float, unite: str) -> float:
    if unite == "°C":
        kelvin = valeur + 273.15
        return kelvin
    elif unite == "°F":
        kelvin = (valeur - 32)/1.8 + 273.15
        if kelvin <= 0:
            raise ValeurPhysiqueInvalide
        return kelvin
    elif unite == "K":
        return valeur
    else:
        raise ValueError
    return None

def convertir_depuis_kelvin(kelvin: float, unite: str) -> float:
    if unite == "°C":
        valeur = kelvin - 273.15
        return valeur
    elif unite == "°F":
        valeur = (kelvin - 273.15)*1.8 + 32
        return valeur
    elif unite == "K":
        return kelvin
    else:
        raise ValueError
    return None

class GazParfait:
    def __init__(self, pression= None, volume= None, temperature= None, moles= None):
        self.pression = pression
        self.volume = volume
        self.temperature = temperature
        self.moles = moles

    def calculer(self, inconnue : str):
        if inconnue == "pression":
            self.pression = (self.moles *self.temperature * 8.314)/self.volume
            if self.volume is None or self.temperature is None or self.moles is None or self.volume < 0 or self.temperature < 0 or self.moles < 0:
                raise ValeurPhysiqueInvalide
            return self.pression

        elif inconnue == "volume":
            self.volume = (self.moles *self.temperature * 8.314)/self.pression
            if self.pression is None or self.temperature is None or self.moles is None or self.pression < 0 or self.temperature < 0 or self.moles < 0:
                raise ValeurPhysiqueInvalide
            return self.volume

        elif inconnue == "temperature":
            self.temperature = (self.pression *self.volume)/(self.moles* 8.314)
            if self.pression is None or self.volume is None or self.moles is None or self.pression < 0 or self.volume < 0 or self.moles < 0:
                raise ValeurPhysiqueInvalide
            return self.temperature

        elif inconnue == "moles":
            self.moles = (self.pression *self.volume)/(self.temperature* 8.314)
            if self.pression is None or self.volume is None or self.temperature is None or self.pression < 0 or self.volume < 0 or self.temperature < 0:
                raise ValeurPhysiqueInvalide
            return self.moles

        elif inconnue != "pression" or inconnue != "volume" or inconnue != "temperature" or inconnue != "moles":
            raise ValueError




