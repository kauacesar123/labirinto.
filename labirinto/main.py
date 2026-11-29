from criar import cria
from saida import sai

if __name__ == "__main__":
    while True:
        print("\033[2J", end="")
        #limpa a tela
        L = cria()
        if sai(L, mostrar=True):
            print("Saída encontrada!")
        else:
            print("O labirinto não tem saída.")
        resposta = input("ENTER para outro labirinto, S para sair: ")
        if resposta.strip().lower() == "s":
            break