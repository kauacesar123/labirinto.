import pytest
from pilhar import Pilha

    
def test_pilha_comeca_vazia():
    P = Pilha()
    assert P.vazia() # Verifica se a pilha está vazia.


def test_empilha_deixa_de_ser_vazia():
    P = Pilha()
    P.empilha(10)  # Adiciona o número 10 à pilha.
    assert not P.vazia()  # Verifica se a pilha não está mais vazia.


def test_ultimo_a_entrar_primeiro_a_sair():
    P = Pilha()
    P.empilha(1) 
    P.empilha(2)  
    P.empilha(3) 
    assert P.desempilha() == 3 # Verifica se o último a entrar foi o primeiro a sair.
    assert P.desempilha() == 2 # Verifica se o número 2 saiu em seguida.
    assert P.desempilha() == 1 # Verifica se o número 1 saiu por último.
    assert P.vazia()


def test_topo_olha_sem_tirar():
    P = Pilha()
    P.empilha("a")
    P.empilha("b")
    assert P.topo() == "b" # Verifica se o topo é "b".
    assert P.topo() == "b" # Verifica novamente se "b" continua no topo.
    


def test_guarda_duplas_linha_coluna():
    P = Pilha()
    P.empilha((2, 3)) # Adiciona uma dupla representando linha e coluna.
    i, j = P.desempilha() # Retira a dupla e guarda os valores em i e j.
    assert (i, j) == (2, 3) # Verifica se os valores retirados estão corretos.


def test_desempilhar_pilha_vazia_da_erro(): 
    P = Pilha()
    with pytest.raises(IndexError):  # Verifica se acontece um erro do tipo IndexError.
        P.desempilha() # Tenta retirar um elemento de uma pilha vazia.


def test_topo_de_pilha_vazia_da_erro():
    P = Pilha()
    with pytest.raises(IndexError):
        P.topo()
