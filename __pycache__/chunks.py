import spacy
nlp =spacy.load("en_core_web_sm")
text="apple is a phone"
doc= nlp(text)
for token in doc:
    print(token.text,token.pos_,token.dep_)