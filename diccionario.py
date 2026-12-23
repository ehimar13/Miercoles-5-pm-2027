meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "67": "Meme de mover los brazos sin sentido",
            
            }

word = input("cual palabra quieres conocer")
if word in meme_dict.keys():
    print("La palabra significa", meme_dict[word] )
else:
    print("la palabra aun no ha sido definida")
