#empty list
nigeria_languages = []

#using .append to add to list
nigeria_languages.append("Hausa")
nigeria_languages.append("Yoruba")
nigeria_languages.append("Igbo")
nigeria_languages.append("Ibibio")

print(nigeria_languages)

#inserting an item
nigeria_languages.insert(4, "Ijaw")
print(nigeria_languages)

#removing item using .remove
nigeria_languages.remove("Igbo")
print(nigeria_languages)

#removing item using .pop
nigeria_languages.pop(-1)
print(nigeria_languages)

#printing an item
print(nigeria_languages[2])

