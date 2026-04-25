import random

# -----------------------
# DATA
# -----------------------

assets = [
    "réseau interne",
    "application de paiement",
    "serveur ERP",
    "système d'inscription",
    "SRV-001", "SRV-002", "SRV-003", "SRV-006",
    "APP-001", "APP-002", "APP-003", "APP-004",
    "serveur Moodle", "base de données étudiants", "tekup-db-01",
    "Gestek ERP", "Microsoft 365", "Active Directory"
]

threats = [
    "attaque DDoS",
    "injection SQL",
    "attaque malware",
    "accès non autorisé",
    "attaque brute force",
    "R-001","R-002",
    "R-003", "R-009",
    "Ransomware",
    "chiffrement des données",
    "phishing",
    "vol de credentials",
    "panne du serveur",
    "accès physique non autorisé",
    "indisponibilité Moodle",
    "injection SQL",
    "attaque brute force"
]

vulnerabilities = [
    "mauvaise configuration",
    "absence de firewall",
    "mot de passe faible",
    "logiciel non mis à jour",
    "absence de chiffrement",
    "absence de contrôle d'accès",
    "absence de MFA",
    "patch manquant",
    "configuration par défaut"
]

controls = [
    "firewall",
    "authentification MFA",
    "antivirus",
    "système de détection d'intrusion",
    "BitLocker",
    "backup quotidien",
    "EDR", "MFA", "formation",
    "cluster HA", "PRA",
    "RBAC", "chiffrement AES",
    "VLAN",
    "badge + camera"
]

templates = [
    # Classic risk
    "Le {asset} est vulnérable à une {threat} en raison de {vuln}.",
    "Une {threat} cible le {asset} à cause de {vuln}.",
    "Le {asset} subit une {threat} à cause de {vuln}.",
    "{asset} exposé à {threat} en raison de {vuln}.",
    "Risque identifié : {threat} sur {asset} dû à {vuln}.",
    "Le {asset} est vulnérable à {threat} en raison de {vuln}.",
    "Une {threat} cible le {asset} à cause de {vuln}.",
    "Risque identifié : {threat} sur {asset} dû à {vuln}.",

    # Control
    "Le {asset} est protégé par {control}.",
    "{control} est utilisé pour sécuriser le {asset}.",
    "La mise en place de {control} protège contre {threat}.",
    "{control} réduit le risque de {threat} sur le {asset}.",

    # Mixed
    "Le {asset} est vulnérable à {threat} mais {control} est en place.",
    "Absence de {control} rend le {asset} exposé à {threat}.",
    
    
    # FORMATS TABLEAUX (Essentiel pour vos fichiers DOCX)
    "ID: {threat} | Menace: {threat} | Actif: {asset} | Traitement: {control}",
    "Risque: {threat} / Actif: {asset} / Score: 15 / Traitement: {control}",
    "{asset} ; {threat} ; {control} ; En cours",
    "Responsable: RSI | Action: {control} pour {asset}",
    
    # Contrôles et protections
    "Le {asset} est protégé par {control}.",
    "{control} réduit le risque de {threat} sur le {asset}."
]

# -----------------------
# SAFE ENTITY ADDER
# -----------------------

def add_entity_safe(text, entities, value, label):
    start = text.find(value)
    if start == -1:
        return

    end = start + len(value)

    # ❌ Avoid overlap
    for s, e, _ in entities:
        if not (end <= s or start >= e):
            return

    entities.append((start, end, label))

# -----------------------
# CREATE EXAMPLE
# -----------------------

def create_example():
    asset = random.choice(assets)
    threat = random.choice(threats)
    vuln = random.choice(vulnerabilities)
    control = random.choice(controls)

    template = random.choice(templates)

    text = template.format(
        asset=asset,
        threat=threat,
        vuln=vuln,
        control=control
    )

    entities = []

    # -----------------------
    # RULE: HANDLE "absence de X"
    # -----------------------
    if "Absence de" in text:
        # Only mark vulnerability, NOT control (avoid overlap)
        add_entity_safe(text, entities, asset, "ASSET")
        add_entity_safe(text, entities, threat, "THREAT")

        # mark full phrase as vulnerability
        vuln_phrase = f"Absence de {control}"
        add_entity_safe(text, entities, vuln_phrase, "VULNERABILITY")

    else:
        add_entity_safe(text, entities, asset, "ASSET")
        add_entity_safe(text, entities, threat, "THREAT")
        add_entity_safe(text, entities, vuln, "VULNERABILITY")
        add_entity_safe(text, entities, control, "CONTROL")

    return (text, {"entities": entities})

# -----------------------
# GENERATE DATASET
# -----------------------

def generate_dataset(n=500):
    data = []
    for _ in range(n):
        example = create_example()

        # extra safety: remove bad entities
        text, ann = example
        clean_entities = []

        for start, end, label in ann["entities"]:
            if 0 <= start < end <= len(text):
                clean_entities.append((start, end, label))

        data.append((text, {"entities": clean_entities}))

    return data


# -----------------------
# TEST
# -----------------------

if __name__ == "__main__":
    data = generate_dataset(10)

    for text, ann in data:
        print(text)
        print(ann)
        print("-" * 50)