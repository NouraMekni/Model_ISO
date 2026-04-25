import json
import random
from faker import Faker

fake = Faker()

# ---------------------------
# DATA SOURCES
# ---------------------------

assets = [
    "Base de données étudiants",
    "Serveur Moodle",
    "Application paiement",
    "Réseau interne",
    "Serveur ERP"
]

threats = [
    "SQL injection",
    "attaque DDoS",
    "phishing",
    "malware",
    "accès non autorisé"
]

vulnerabilities = [
    "absence de validation des entrées",
    "mot de passe faible",
    "absence de firewall",
    "logiciel non mis à jour",
    "mauvaise configuration réseau"
]

treatments = [
    "implémenter firewall",
    "ajouter authentification MFA",
    "mettre à jour logiciel",
    "chiffrement des données",
    "audit de sécurité"
]

actors = [
    "Étudiants",
    "Enseignants",
    "Ministère",
    "Fournisseur Cloud",
    "Banque"
]

# ---------------------------
# GENERATORS
# ---------------------------

def generate_scope():
    text = f"""
    Le SMSI couvre les systèmes suivants :
    {random.choice(assets)}, {random.choice(assets)}.
    Localisation : {fake.city()}.
    Exclusion : appareils personnels.
    """
    return {
        "text": text.strip(),
        "label": "scope",
        "clause": 4
    }

def generate_risk():
    asset = random.choice(assets)
    threat = random.choice(threats)
    vuln = random.choice(vulnerabilities)

    text = f"""
    Actif: {asset}
    Menace: {threat}
    Vulnérabilité: {vuln}
    Impact: élevé
    Probabilité: moyenne
    """

    return {
        "text": text.strip(),
        "label": "risk",
        "clause": 6,
        "entities": {
            "asset": asset,
            "threat": threat,
            "vulnerability": vuln
        }
    }

def generate_treatment():
    risk = random.choice(threats)
    treatment = random.choice(treatments)

    text = f"""
    Risque: {risk}
    Traitement: {treatment}
    Responsable: {fake.name()}
    Deadline: {fake.date()}
    """

    return {
        "text": text.strip(),
        "label": "treatment",
        "clause": 6
    }

def generate_incident():
    text = f"""
    Incident détecté le {fake.date()} :
    {random.choice(threats)} sur {random.choice(assets)}.
    Action: blocage accès.
    """

    return {
        "text": text.strip(),
        "label": "incident",
        "clause": 8
    }

def generate_audit():
    text = f"""
    Audit interne réalisé le {fake.date()}.
    Constat: absence de {random.choice(['MFA', 'firewall', 'politique sécurité'])}.
    Conclusion: non conforme partiel.
    """

    return {
        "text": text.strip(),
        "label": "audit",
        "clause": 9
    }

def generate_interested_party():
    actor = random.choice(actors)
    text = f"""
    Partie intéressée: {actor}
    Exigence: sécurité des données
    Impact: élevé
    """

    return {
        "text": text.strip(),
        "label": "interested_party",
        "clause": 4
    }

# ---------------------------
# MAIN GENERATOR
# ---------------------------

def generate_dataset(n_samples=1000):
    dataset = []

    generators = [
        generate_scope,
        generate_risk,
        generate_treatment,
        generate_incident,
        generate_audit,
        generate_interested_party
    ]

    for _ in range(n_samples):
        gen = random.choice(generators)
        dataset.append(gen())

    return dataset

# ---------------------------
# SAVE FILE
# ---------------------------

if __name__ == "__main__":
    data = generate_dataset(1000)

    with open("iso27001_dataset.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print("✅ Dataset généré : iso27001_dataset.json")