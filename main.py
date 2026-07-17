import random

def jogo():
    numero_aleatorio = random.randint(1, 100)
    print("Pensei em um número de 1 a 100.")

    jogando = True 
    while jogando:       
        try:
            numerouser = int(input("\nDigite seu palpite: "))
        except ValueError:
            print("Somente números")
            continue
        
        if numerouser == numero_aleatorio:
            print("🎉 Você acertou de primeira!!! Parabéns!")
            jogando = False 
        else:
            if numerouser > numero_aleatorio:
                print("O número secreto é MENOR do que o seu palpite.")
            else:
                print("O número secreto é MAIOR do que o seu palpite.")
            
            while True:
                resposta = input("Eita, você errou! Quer tentar novamente? (sim/não): ").lower()
                
                if resposta == "sim":
                    break  
                elif resposta == "não":
                    print("Até a próxima!!!")
                    jogando = False  
                    break
                else:
                    print("❌ Resposta inválida! Digite apenas 'sim' ou 'não'.")               

def boasvindas():
    print("Olá, seja bem-vindo ao jogo de adivinhação!")

    inicio = True
    while inicio:
        inicio = input("Deseja iniciar o game? Digite sim ou não: ")

        if inicio == "sim":
            print("Então vamos lá!!!")
            jogo()
            inicio = False
        elif inicio == "não":
            print("Até mais!!!")
            inicio = False
        else:
            print("Resposta incorreta")

boasvindas()