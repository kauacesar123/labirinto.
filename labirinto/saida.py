from pilhar import Pilha
from criar import N, LIVRE, VISITADA, BECO, exibe

def sai(L, mostrar=False):
    i, j = 2, 2
    #o rato começa na entrada
    P = Pilha()
    #a memória do caminho

    while True:
        L[i][j] = VISITADA
        #marca que o rato passou por aqui

        if L[i][j + 1] == LIVRE:
            P.empilha((i, j))
            j = j + 1
            #anda para a DIREITA
        elif L[i + 1][j] == LIVRE:
            P.empilha((i, j))
            i = i + 1
            #anda para BAIXO
        elif L[i][j - 1] == LIVRE:
            P.empilha((i, j))
            j = j - 1
            #anda para a ESQUERDA
        elif L[i - 1][j] == LIVRE:
            P.empilha((i, j))
            i = i - 1
            #anda para CIMA
        elif P.vazia():
            return False
            #preso e sem caminho para voltar: o labirinto não tem saída
        else:
            L[i][j] = BECO
            #aqui não tem saída
            i, j = P.desempilha()
            #volta para a casa anterior

        if mostrar:
            exibe(i, j, L)

        if i == N - 1 and j == N:
            return True
            #chegou na saída