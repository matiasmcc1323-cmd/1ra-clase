meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o vergonzoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Algo que da risa",
            "ROFL": "una respuesta a una broma",
            "SHEESH": "ligera desaprobación",
            "CREEPY": "aterrador, siniestro",
            "AGGRO": "ponerse agresivo/enojado"
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print("Significado de", word)
    print(meme_dict[word])
    
else:
    print("Esta palabra aun no esta disponible")
