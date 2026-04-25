import spacy
import random
from spacy.training.example import Example
from data import generate_dataset


# ----------------------- # LOAD DATA # -----------------------

TRAIN_DATA = generate_dataset(1000)


# ----------------------- # CREATE MODEL # -----------------------

nlp = spacy.blank("fr")
ner = nlp.add_pipe("ner")

# Labels
labels = ["ASSET", "THREAT", "VULNERABILITY", "CONTROL"]
for label in labels:
    ner.add_label(label)

ruler = nlp.add_pipe("entity_ruler", before="ner")



patterns = [
    {"label": "ASSET", "pattern": [{"TEXT": {"REGEX": "^SRV-\d{3}$"}}]},
    {"label": "ASSET", "pattern": [{"TEXT": {"REGEX": "^APP-\d{3}$"}}]},
    {"label": "THREAT", "pattern": [{"TEXT": {"REGEX": "^R-\d{3}$"}}]},
]

ruler.add_patterns(patterns)

    
    
# ----------------------- # TRAINING # -----------------------

optimizer = nlp.begin_training()

print("🚀 Début de l'entraînement...")
for epoch in range(30):
    random.shuffle(TRAIN_DATA)
    losses = {}
    for text, annotations in TRAIN_DATA:
        doc = nlp.make_doc(text)
        example = Example.from_dict(doc, annotations)
        nlp.update([example], sgd=optimizer, losses=losses)
    if epoch % 5 == 0:
        print(f"Epoch {epoch}, Losses: {losses}")
    
    

print("✅ Training finished")

nlp.to_disk("model_iso")
print("✅ Model saved")


# --------- Test sur une phrase inédite (Mélange ID et texte) ---------

test_text = "Le SRV-002 est exposé à un Ransomware car il n'y a pas de backup quotidien."
doc = nlp(test_text)
print("\n🔍 RÉSULTAT DU TEST :")
for ent in doc.ents:
    print(f"{ent.text} --> {ent.label_}")