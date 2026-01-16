meme_dict = {
    "STALKEAR": "Investigar a vida de alguém online;", "BETA": "Uma pessoa que é inferior a outra;","SIGMA": "Alguém respeitado;","AURA ou EGO": "A presença que uma pessoa tem;","MOGADO": "Alguém que foi humilhado ou superado;","HYPE": "Algo que explodiu de repente ou algo que as pessoas botam muita fé;","RAGE": "Um momento de raiva em jogos;","FAZ O L":"Você se deu mal e só pode chorar"
}

word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    print(meme_dict[word])

else:
        print('Não foi possível achar essa palavra:<')
