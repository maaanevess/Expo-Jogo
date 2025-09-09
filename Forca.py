import os  # cores
import time  # importar time para o delay

TEMPO_DELAY = 1  # define o valor do delay de forma geral

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear') # Limpa a tela


palavras = [
    'PYTHON', 'STRING', 'ALGORITIMOS', 'COMPUTADOR', 'TABELA'
] # Lista com as palavras que serão usadas 

indice_palavra = 0  # Controle de qual palavra usar

def jogar(palavra): # Recebe a palavra da rodada
    limpar_tela()  # Limpa a tela ao iniciar uma nova partida

    letras_descobertas = []  # Lista que guarda as letras corretas já descobertas
    letras_erradas = []  # Lista que guarda as letras que foram erradas
    tentativas = 4  # Número de tentativas permitidas para errar

    while tentativas > 0: # Loop que roda enquanto ainda houver tentativas
        exibicao = '' # String que vai mostrar a palavra com letras descobertas ou nulo
        for letra in palavra: # Percorre cada letra da palavra
            if letra in letras_descobertas: # Se a letra já foi descoberta
                exibicao += f"\033[32m{letra} \033[0m" # verde
            else:
                exibicao += '_ '  # Se não, mostra um sublinhado


        print("\033[34mJOGO DA FORCA 🕹️​\033[0m")  # Azul
        print("Adivinhe a palavra!\n") 
        print(f"\nPalavra: {exibicao.strip()}")  # Mostra a palavra com acertos e nulo
        print(f"\033[31mLetras erradas:\033[0m {' '.join(letras_erradas)}")  # Vermelho
        print(f"Tentativas restantes: {tentativas}")  

        if all(letra in letras_descobertas for letra in palavra):  # Verifica as letras descobertas
            print(f"\n\033[34mParabéns! Você acertou a palavra: {palavra}\033[0m") 
            return  #volta ao menu principal

        tentativa = input("Digite uma letra: ").strip().upper() 
        #Lê a letra do jogador, remove espaços e converte para maiúscula


        if len(tentativa) != 1 or not tentativa.isalpha():  # Valida se é uma letra 
            print("\033[33mDigite apenas UMA letra válida.\033[0m")  # Amarelo
            time.sleep(TEMPO_DELAY)  
            limpar_tela()  
            continue  


        if tentativa in letras_descobertas or tentativa in letras_erradas:  # Verifica se a letra já foi tentada
            print("\033[33mVocê já tentou essa letra.\033[0m")  # Amarelo
            time.sleep(TEMPO_DELAY)  
            limpar_tela()  
            continue  


        if tentativa in palavra:  # Verifica se a letra digitada está na palavra
            print(f"\033[32mBoa! A letra '{tentativa}' está na palavra.\033[0m")  # Verde
            letras_descobertas.append(tentativa)  # Adiciona a letra à lista de letras corretas
        else:
            print(f"\033[31mA letra '{tentativa}' não está na palavra.\033[0m")  # Vermelho
            letras_erradas.append(tentativa)  # Adiciona a letra à lista de letras erradas
            tentativas -= 1  # Reduz o número de tentativas 


        time.sleep(TEMPO_DELAY)
        limpar_tela()

    print(f"\n\033[31mGame Over! A palavra era: {palavra}\033[0m") # Vermelho


# Loop do jogo
while True:
    palavra_atual = palavras[indice_palavra] # Pega a próxima palavra da lista com base no índice atual
    jogar(palavra_atual) # Joga a palavra atual 

    indice_palavra = (indice_palavra + 1) % len(palavras)
 # Avança para a próxima palavra, reinicia do começo se passar do fim


    resposta = input("\n\033[34mQuer jogar de novo? (s/n): \033[0m").strip().lower() # Azul
    if resposta not in ['s', 'sim']:
        print("\033[34mObrigado por jogar!\033[0m") # Azul
        break # Encerra o loop e finaliza o programa
