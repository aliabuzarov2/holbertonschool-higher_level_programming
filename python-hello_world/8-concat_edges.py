#!/usr/bin/python3
text = "Python is an interpreted, interactive, object-oriented programming\
 language that combines remarkable power with very clear syntax"
text = f"{text[text.find('object-oriented programming'):text.find('object-oriented programming') + len('object-oriented programming')]} {text[text.find('with'):text.find('with') + len('with')]} {text[text.find('Python'):text.find('Python') + len('Python')]}"
print(text)
