import random
#import random serve para trazer um módulo do Python que sorteia números.
import time
#import time traz o "relógio" do Python, para dar pausas entre os passos.

N = 15
#basicamente para eu criar um quadrado do 15 por 15

LIVRE = 0
PAREDE = 1
VISITADA = 2
BECO = 3

def cria():
    
    L = [[LIVRE] * (N + 1) for _ in range(N + 1)]
    
    #uma fileira de 16 casas, todas valendo 0 (livre) e ele começa contando do zero então se eu quero 15 eu tenho que assumar mais um 0,1,2...13,14 e 15
    #basicamente esses mesmo código só que resumido
    ''' 
        L = []
        for _ in range(N + 1):
            linha = [LIVRE] * (N + 1)
            L.append(linha)
            
    '''
    
    for i in range(1, N + 1):
        L[1][i] = PAREDE
        #vai criar uma parede na primeira linha da primeira coluna(a primeira execução)
        L[N][i] = PAREDE
        #vai criar uma parede nA 15 linha da primeira coluna (a primeira execução)
        L[i][1] = PAREDE
        L[i][N] = PAREDE

    
    for i in range(2, N):
        for j in range(2, N):
            if random.randint(0, 2) == 0:
            #sorteia um número: 0, 1 ou 2 n = 0 e parade
                L[i][j] = PAREDE
            else:
                L[i][j] = LIVRE


    L[2][2] = LIVRE     
    #entrada   
    L[N - 1][N] = LIVRE  
    #saída  
    return L

SIMBOLO = {LIVRE: ' ', PAREDE: '#', VISITADA: '.', BECO: 'x'}
#tabelinha de tradução: número -> desenho

def exibe(x, y, L):
    print("\033[H", end="")
    #Sem essa linha, cada vez que o rato andasse, o labirinto seria desenhado embaixo do anterior, e a tela viraria uma pilha de labirintos.
    #volta o cursor para o topo da tela (igual ao gotoxy(1,1) do livro)
    #\033 é uma tecla invisível chamada ESC. Ela avisa o terminal: "o que vem agora é uma ordem, não é texto".
    #[H é a ordem em si: "vai para o topo" (H de home, casa/início).
    #end="" faz o print não pular linha
    for i in range(1, N + 1):
        linha = ""
        for j in range(1, N + 1):
            if i == x and j == y:
                linha += "@"
                #o rato está nesta casa
            else:
                linha += SIMBOLO[L[i][j]]
                #consulta a tabelinha para saber o desenho
        print(linha)
    time.sleep(0.15)
    #espera 0,15 segundo para dar tempo de ver


