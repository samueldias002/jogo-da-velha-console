import os

def criar_tabuleiro():
    """Cria um tabuleiro 3x3 vazio para o jogo da velha."""
    return [["-" for _ in range(3)] for _ in range(3)]

def imprimir_na_tela(tabuleiro):
    """Exibe o tabuleiro do jogo da velha."""
    os.system("cls" if os.name == "nt" else "clear")
    print("  0   1   2 ")  # Rótulos das colunas
    for i, linha in enumerate(tabuleiro):
        print(f"{i} {' | '.join(linha)}")
        print("-" * 9)
    print()

def jogada(tabuleiro, linha, coluna, simbolo):
    """Realiza uma jogada no tabuleiro se a posição for válida."""
    if tabuleiro[linha][coluna] == "-":
        tabuleiro[linha][coluna] = simbolo
        return tabuleiro
    else:
        print("Jogada inválida")
        return tabuleiro

def alterna_jogador(jogador_atual):
    """Alterna o jogador atual (X para O ou vice-versa)."""
    return "O" if jogador_atual == "X" else "X"

def verifica_vitoria(tabuleiro, jogador):
    """Verifica se o jogador atual venceu."""
    # Verifica linhas
    for i in range(3):
        if tabuleiro[i][0] == jogador and tabuleiro[i][1] == jogador and tabuleiro[i][2] == jogador:
            return True

    # Verifica colunas
    for j in range(3):
        if tabuleiro[0][j] == jogador and tabuleiro[1][j] == jogador and tabuleiro[2][j] == jogador:
            return True

    # Verifica diagonais
    if tabuleiro[0][0] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][2] == jogador:
        return True
    if tabuleiro[0][2] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][0] == jogador:
        return True

    return False


def verificar_empate(tabuleiro):
    """Verifica se o jogo terminou em empate (sem espaços vazios)."""
    for linha in tabuleiro:
        for coluna in linha:
            if coluna == "-":
                return False
    return True

def ler_posicao(tabuleiro, jogador, nome_jogador):
    """Lê uma jogada válida do jogador."""
    while True:
        try:
            linha = int(input(f"{nome_jogador} (Jogador {jogador}), digite a LINHA (0-2): "))
            coluna = int(input(f"{nome_jogador} (Jogador {jogador}), digite a COLUNA (0-2): "))
            if 0 <= linha <= 2 and 0 <= coluna <= 2:
                if tabuleiro[linha][coluna] == "-":
                    return linha, coluna
                else:
                    print("Posição já ocupada! Escolha outra.")
            else:
                print("Posição fora do tabuleiro (válido: 0, 1, 2). Tente novamente.")
        except ValueError:
            print("Entrada inválida: use números inteiros entre 0 e 2. Tente novamente.")

def mostrar_placar(nome_x, nome_o, vitorias_x, vitorias_o, empates):
    """Exibe o placar atual do jogo."""
    print("\n=== Placar ===")
    print(f"{nome_x} (X): {vitorias_x} vitórias")
    print(f"{nome_o} (O): {vitorias_o} vitórias")
    print(f"Empates: {empates}\n")

def main():
    """Loop principal do jogo."""
    # Solicita os nomes dos jogadores
    nome_x = input("Digite o nome do jogador X: ").strip() or "Jogador X"
    nome_o = input("Digite o nome do jogador O: ").strip() or "Jogador O"
    
    vitorias_x = 0
    vitorias_o = 0
    empates = 0
    
    while True:
        tabuleiro = criar_tabuleiro()
        jogador = "X"
        nome_atual = nome_x if jogador == "X" else nome_o
        
        while True:
            imprimir_na_tela(tabuleiro)
            print(f"Vez de {nome_atual} (Jogador {jogador})")
            linha, coluna = ler_posicao(tabuleiro, jogador, nome_atual)
            
            # Realiza a jogada
            if jogada(tabuleiro, linha, coluna, jogador):
                # Verifica vitória
                if verifica_vitoria(tabuleiro, jogador):
                    imprimir_na_tela(tabuleiro)
                    print(f"{nome_atual} (Jogador {jogador}) venceu!")
                    if jogador == "X":
                        vitorias_x += 1
                    else:
                        vitorias_o += 1
                    break
                
                # Verifica empate
                if verificar_empate(tabuleiro):
                    imprimir_na_tela(tabuleiro)
                    print("Empate! Deu Velha!")
                    empates += 1
                    break
                
                # Alterna jogador
                jogador = alterna_jogador(jogador)
                nome_atual = nome_x if jogador == "X" else nome_o
        
        mostrar_placar(nome_x, nome_o, vitorias_x, vitorias_o, empates)
        
        # Pergunta se quer jogar novamente
        continuar = input("Deseja jogar novamente? (s/n): ").lower()
        if continuar != "s":
            print(f"Fim de jogo! Obrigado por jogar, {nome_x} e {nome_o}! 😊")
            break


main()