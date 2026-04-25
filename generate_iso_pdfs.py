from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import random
from faker import Faker

fake = Faker()

styles = getSampleStyleSheet()

# ---------------------------
# DATA
# ---------------------------

assets = [
    "Serveur Moodle",
    "Base de données étudiants",
    "Application de paiement",
    "Réseau interne"
]

threats = [
    "attaque DDoS",
    "injection SQL",
    "phishing",
    "accès non autorisé"
]

vulns = [
    "absence de firewall",
    "mot de passe faible",
    "logiciel non mis à jour",
    "absence de chiffrement"
]

# ---------------------------
# PDF GENERATOR
# ---------------------------

def generate_risk_doc(filename):
    doc = SimpleDocTemplate(filename)
    content = []

    content.append(Paragraph("Analyse des Risques - Université Numérique", styles["Title"]))
    content.append(Spacer(1, 12))

    for _ in range(5):
        asset = random.choice(assets)
        threat = random.choice(threats)
        vuln = random.choice(vulns)

        text = f"""
        Actif: {asset}<br/>
        Menace: {threat}<br/>
        Vulnérabilité: {vuln}<br/>
        Impact: élevé<br/>
        Probabilité: moyenne<br/>
        """
        content.append(Paragraph(text, styles["Normal"]))
        content.append(Spacer(1, 10))

    doc.build(content)


def generate_audit_doc(filename):
    doc = SimpleDocTemplate(filename)
    content = []

    content.append(Paragraph("Rapport d'Audit SMSI", styles["Title"]))
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"Date: {fake.date()}", styles["Normal"]))
    content.append(Spacer(1, 12))

    issues = [
        "Absence de MFA",
        "Politique non mise à jour",
        "Absence de journalisation",
        "Contrôle d'accès insuffisant"
    ]

    for issue in issues:
        content.append(Paragraph(f"Non-conformité: {issue}", styles["Normal"]))
        content.append(Spacer(1, 8))

    doc.build(content)


def generate_scope_doc(filename):
    doc = SimpleDocTemplate(filename)
    content = []

    content.append(Paragraph("Périmètre SMSI", styles["Title"]))
    content.append(Spacer(1, 12))

    text = f"""
    Le SMSI couvre les systèmes suivants:
    - {random.choice(assets)}
    - {random.choice(assets)}
    Localisation: {fake.city()}
    Exclusions: appareils personnels
    """

    content.append(Paragraph(text, styles["Normal"]))
    doc.build(content)


# ---------------------------
# MAIN
# ---------------------------

if __name__ == "__main__":
    generate_risk_doc("risk_doc.pdf")
    generate_audit_doc("audit_doc.pdf")
    generate_scope_doc("scope_doc.pdf")

    print("✅ PDFs générés")