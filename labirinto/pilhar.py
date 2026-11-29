class Pilha:

    def __init__(self):
        self.itens = []
        #a pilha começa vazia (igual ao inicia(P) do livro)

    def vazia(self):
        return len(self.itens) == 0
        #True se não tem nada na pilha (igual ao vaziap(P) do livro)

    def empilha(self, x):
        self.itens.append(x)
        #coloca x em cima da pilha

    def desempilha(self):
        if self.vazia():
            raise IndexError("pilha vazia")
            #não dá para tirar de uma pilha vazia
        return self.itens.pop()
        #tira o de cima e devolve

    def topo(self):
        if self.vazia():
            raise IndexError("pilha vazia")
        return self.itens[-1]
        #só olha o de cima, sem tirar