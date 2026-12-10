#alunosresenhudos

lista_alunos = []

def inserir():
    nome = input("Digite o nome do caba ai: ")
    lista_alunos.append(nome)
    print(f"[OK] O aluno {nome} foi inserido.")
    print("Lista atual:", lista_alunos)
    
def consultar():
    nome = input("Digite o nome para consultar na lista de alunos: ")
    posicao = -1
    for i in range(len(lista_alunos)):
        if lista_alunos[i].lower() == nome.lower():
            posicao = i
            break
            
    if posicao != -1:
        print(f"[OK] O aluno {lista_alunos[posicao]} está na posição {posicao}.")
    else:
        print(f"[AVISO] O aluno {nome} não está na lista.")
    print("Lista atual:", lista_alunos)

def excluir():
    print("Excluir por: 1 | Nome   2 | Posição")
    r = input("Digite a opção: ")
    
    if r == "1":
        nome = input("Digite o nome do aluno para excluir: ")
        posicao = -1
        for i in range(len(lista_alunos)):
            if lista_alunos[i].lower() == nome.lower():
                posicao = i
                break
                
        if posicao != -1:
            excluido = lista_alunos.pop(posicao)
            print(f"[OK] O aluno {excluido} foi excluído.")
        else:
            print(f"[AVISO] O aluno {nome} não está na lista.")
            
    elif r == "2":
        pos = int(input("Digite a posição para excluir: "))
        if 0 <= pos < len(lista_alunos):
            excluido = lista_alunos.pop(pos)
            print(f"[OK] O aluno {excluido} da posição {pos} foi excluído.")
        else:
            print(f"[AVISO] A posição {pos} não existe na lista.")
    else:
        print("[ERRO] Opção inválida.")
        
    print("Lista atual:", lista_alunos)
    
def ordenar():
    print("Ordenar em: 1 | Crescente   2 | Decrescente")
    r = input("Digite a opção: ")
    
    if r == "1":
        lista_alunos.sort(key=str.lower)
        print("[OK] Lista ordenada em ordem crescente.")
    elif r == "2":
        lista_alunos.sort(key=str.lower, reverse=True)
        print("[OK] Lista ordenada em ordem decrescente.")
    else:
        print("[ERRO] Opção inválida.")
        
    print("Lista atual:", lista_alunos)

def maior_elemento():
    if len(lista_alunos) > 0:
        print(f"[OK] O último aluno na ordem alfabética é {max(lista_alunos, key=str.lower)}.")
    else:
        print("[AVISO] A lista está vazia.")
    print("Lista atual:", lista_alunos)

def menor_elemento():
    if len(lista_alunos) > 0:
        print(f"[OK] O primeiro aluno na ordem alfabética é {min(lista_alunos, key=str.lower)}.")
    else:
        print("[AVISO] A lista está vazia.")
    print("Lista atual:", lista_alunos)

def mostrar_todos():
    print("Lista atual:", lista_alunos)
    print(f"Quantidade de alunos: {len(lista_alunos)}")

def atualizar():
    nome = input("Digite o nome do aluno que será atualizado: ")
    posicao = -1
    for i in range(len(lista_alunos)):
        if lista_alunos[i].lower() == nome.lower():
            posicao = i
            break
            
    if posicao != -1:
        antigo = lista_alunos[posicao]
        novo_nome = input("Digite o novo nome: ")
        lista_alunos[posicao] = novo_nome
        print(f"[OK] O aluno {antigo} agora se chama {novo_nome}.")
    else:
        print(f"[AVISO] O aluno {nome} não está na lista.")
    print("Lista atual:", lista_alunos)


# ----- MENU PRINCIPAL -----
while True:
    print()
    print("========== MENU ==========")
    print("1 | Inserir um aluno")
    print("2 | Consultar um aluno")
    print("3 | Excluir um aluno")
    print("4 | Ordenar a lista de alunos")
    print("5 | Maior (último na ordem alfabética)")
    print("6 | Menor (primeiro na ordem alfabética)")
    print("7 | Mostrar todos os alunos")
    print("8 | Atualizar o nome de um aluno")
    print("0 | Sair")
    print("==========================")
    op = input("Digite a opção: ")

    if op == "1":
        inserir()
    elif op == "2":
        consultar()
    elif op == "3":
        excluir()
    elif op == "4":
        ordenar()
    elif op == "5":
        maior_elemento()
    elif op == "6":
        menor_elemento()
    elif op == "7":
        mostrar_todos()
    elif op == "8":
        atualizar()
    elif op == "0":
        break
    else:
        print("[ERRO] Opção inválida. Escolha uma opção do menu.")
        continue

    # ----- Voltar ao menu ou sair -----
    resposta = ""
    while resposta != "1" and resposta != "0":
        print()
        print("1 | Voltar ao menu    0 | Sair do programa")
        resposta = input("Digite a opção: ")
        if resposta != "1" and resposta != "0":
            print("[ERRO] Opção inválida.")
            
    if resposta == "0":
        break

print("Encerrando o programa. Até logo!")