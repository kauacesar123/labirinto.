import pytest
from pilhar import Pilha

    
def test_pilha_comeca_vazia():
    P = Pilha()
    assert P.vazia()


def test_empilha_deixa_de_ser_vazia():
    P = Pilha()
    P.empilha(10)
    assert not P.vazia()


def test_ultimo_a_entrar_primeiro_a_sair():
    P = Pilha()
    P.empilha(1)
    P.empilha(2)
    P.empilha(3)
    assert P.desempilha() == 3
    assert P.desempilha() == 2
    assert P.desempilha() == 1
    assert P.vazia()


def test_topo_olha_sem_tirar():
    P = Pilha()
    P.empilha("a")
    P.empilha("b")
    assert P.topo() == "b"
    assert P.topo() == "b"
    


def test_guarda_duplas_linha_coluna():
    P = Pilha()
    P.empilha((2, 3))
    i, j = P.desempilha()
    assert (i, j) == (2, 3)


def test_desempilhar_pilha_vazia_da_erro():
    P = Pilha()
    with pytest.raises(IndexError):
        P.desempilha()


def test_topo_de_pilha_vazia_da_erro():
    P = Pilha()
    with pytest.raises(IndexError):
        P.topo()