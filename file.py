import json

class professeur:
    def __init__(self, N, p, a, s):
        self.nom = N
        self.prenom = p
        self.tel = ""
        self.specialite = ""
        self.salaire = s
        self.anciennete = 0
        self.etat_familial = ""
        self.dateNaissance = ""
        self.adresse = a
        self.email = ""

    def calculsalairetotal(self):
        return self.salaire + (self.anciennete // 5) * 2000

    def toDictr(self):
        dictprofesseur = {
            "nom": self.nom,
            "prenom": self.prenom,
            "tel": self.tel,
            "specialite": self.specialite,
            "salaire": self.salaire,
            "anciennete": self.anciennete,
            "etat_familial": self.etat_familial,
            "dateNaissance": self.dateNaissance,
            "adresse": self.adresse,
            "email": self.email
        }
        return dictprofesseur

    @staticmethod
    def fromDictr(dictprofesseur):
        N = dictprofesseur.get("nom", "")
        p = dictprofesseur.get("prenom", "")
        a = dictprofesseur.get("adresse", "")
        s = dictprofesseur.get("salaire", 0)
        professeur1 = professeur(N, p, a, s)
        professeur1.tel = dictprofesseur.get("tel", "")
        professeur1.specialite = dictprofesseur.get("specialite", "")
        professeur1.anciennete = dictprofesseur.get("anciennete", 0)
        professeur1.etat_familial = dictprofesseur.get("etat_familial", "")
        professeur1.dateNaissance = dictprofesseur.get("dateNaissance", "")
        professeur1.email = dictprofesseur.get("email", "")
        return professeur1

    def enregistrer(self):
        with open(f"prof{self.nom}_{self.prenom}.json", "w", encoding="utf-8") as file:
            json.dump(self.toDictr(), file, indent=4, ensure_ascii=False)