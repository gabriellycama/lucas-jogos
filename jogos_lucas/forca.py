def jogar_forca():
    print("-------------------------------")
    print("\nBem vindo ao jogo da forca!\n")
    print("-------------------------------")
  #lista = ["_ _ _ _ _ _ _ _ _ _ _"]

    palavra_secreta = "processador"
    letras_acertadas = ["_","_","_","_","_","_","_","_","_","_","_",]
    perdeu = False
    acertou = False

    while (not perdeu and not acertou):
        chute = input("Escreva uma letra: ")
        chute = chute.strip()

        #index define a posição da letra
        index = 0

        for letra in palavra_secreta:
            if (chute.upper() == letra.upper()):
                letras_acertadas[index] =letra
                print(f"A letra {chute} está na posição {index}")
                print(letras_acertadas)
            index = index + 1

if(__name__ == "__main__"):
    jogar_forca()