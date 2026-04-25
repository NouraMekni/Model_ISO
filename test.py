import spacy

nlp = spacy.load("en_core_web_sm")

doc = nlp("Moodle server is vulnerable to DDoS attack")

for ent in doc.ents:
    print(ent.text, ent.label_)