meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Una forma de reírse",
            "ROFL":"Una respuesta a una broma",
            "CREEPY":"algo aterrador o que da mucho miedo",
            "OG":"algo muy bueno o como EXPERTO",
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!)(): ").upper()

if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print("El significado es:", meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("Palabra no encontrada. Intenta otra vez")
