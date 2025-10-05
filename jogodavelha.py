def interface():
    print("  0   1   2 ")
    print("0 [{}] [{}] [{}]".format(tabuleiro[0][0],tabuleiro[0][1],tabuleiro[0][2]))
    print("1 [{}] [{}] [{}]".format(tabuleiro[1][0],tabuleiro[1][1],tabuleiro[1][2]))
    print("2 [{}] [{}] [{}]".format(tabuleiro[2][0],tabuleiro[2][1],tabuleiro[2][2]))



tabuleiro = [[" "," "," "],[" "," "," "],[" "," "," "],]

parar = False
rodada = "X"
Jogadas = 0 

while parar == False:
    interface()

    linha = int(input("Digite a linha escolhida:"))
    coluna = int(input("Digite a coluna escolhida:"))

    if rodada == "X":
        tabuleiro[linha][coluna] = "X"
        Jogadas += 1 
        rodada = "O"


    elif rodada == "O" :
        tabuleiro[linha][coluna] = "O"
        Jogadas += 1 
        rodada = "X"

        if Jogadas == 9:
            interface()
            print("Empate")
            parar = True

print("Programa Encerrado")