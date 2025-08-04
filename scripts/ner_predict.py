import spacy

nlp = spacy.load("output_model")

text ="Rahul Singh completed his B.Tech in Computer Science from IIT Bombay."

doc = nlp(text)

for ent in doc.ents:
    print(ent.text, "->", ent.label_)
