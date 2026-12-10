turma = []     
##_____________________________________________________________________##
##_____________________________________________________________________##
def cadastrar():
    nome = input("\n\nDigite o nome do novo aluno: ")
    while True:
        matricula = int(input("Digite a matrícula do aluno: "))
        matriculatrue = False
        for aluno in turma:
            if aluno["matricula"] == matricula:
                matriculatrue = True
                break
                
        if matriculatrue:
            print("\npia outro caba já tem essa matrícula, pega outra")
        else:
            break
    idade= int(input("Digite a idade do aluno: "))
    curso = (input("Digite o curso do aluno: "))
    while True:
            módulo = int(input("Digite o módulo do aluno (mod 1 ao mod 8): "))
            if 1 <= módulo <= 8:
                break
            print("\n[ERROR] Pia não é possível tu tá alucinando não existe módulo além de 1 até 8!")
    matéria = (input("Digite a matéria favorita do aluno"))
    aluno = {  
        "nome" : nome,
        "matricula" : matricula,
        "idade" : idade,
        "curso" : curso,
        "módulo" : módulo,
        "matéria" : matéria
        }
    turma.append(aluno)
##_____________________________________________________________________##  
##_____________________________________________________________________##
def excluir():  
    excluir= input("\n\nDigite o aluno que você deseja excluir: ")
    euencontreieuencontrei = False
    for aluno in turma:
        if aluno["nome"] == excluir:
            backup= turma.remove(aluno)
            print(f"alright, excluindo o aluno {excluir}")
            euencontreieuencontrei = True   
            break
    if not euencontreieuencontrei:
        print("Pia, esse cara nem existe nessa turma home, como vai deletar algo que nem existe\n\n")
##_____________________________________________________________________##
##_____________________________________________________________________##
def procurar():     
    ler= input("\n\nDigite o aluno que você deseja buscar: ")
    euencontreieuencontrei = False
    for aluno in turma:
        if aluno["nome"] == ler:
            print(f"e não é que o pia existe? aqui as informações dele: {aluno}")
            euencontreieuencontrei = True   
            break
    if not euencontreieuencontrei:
        print("Pia, esse cara nem existe nessa turma home\n\n")
##_____________________________________________________________________##
##_____________________________________________________________________##
def alterar():
     at= input("\n\nqual o aluno que tu vai mudar as informação pia:")
     euencontreieuencontrei = False
     for aluno in turma:
        if aluno["nome"] == at:
            euencontreieuencontrei = True
            print ("\nE não é que achamo o pia, aqui o que você pode fazer: \n\n")
            print("Digite 1 para mudar o nome do aluno")
            print("Digite 2 para mudar a matrícula do aluno")
            print("Digite 3 para corrigir a idade do aluno")
            print("Digite 4 para mudar o curso frequentado pelo aluno")
            print("Digite 5 para mudar a matéria favorita do aluno")
            options = int(input("selecione uma opção piazote: "))
            if options==1:
                aluno["nome"] = input("qual é o novo nome do pia: ")    
                print("pronto, alteramo o nome do teu pia")
            elif options==2:
                aluno["matricula"] = int(input("qual é a nova matricula do pia: "))
                print("pronto, mudamo a matricula do teu pia, tá feliz agora?")
            elif options==3:
                aluno["idade"] = int(input("qual é a idade real do pia: "))
                print("pronto, mudamo a idade do teu pia, tá feliz agora?")
            elif options==4:
                aluno["curso"] = input("qual o curso que o pia vai cursar: ")
                print("pronto, agora mudamo o curso do teu pia, tá feliz agora?")
            elif options==5:
                aluno["matéria"] = input("qual a nova matéria favorita do pia: ")
                print("pronto, agora atualizamo a matéria favorita do pia, tá feliz agora?")
            else:
                print("\nta alucinando pia, essa opção nem existe [ERROR]")
##_____________________________________________________________________##
##_____________________________________________________________________##
def listar():
    print("Vamo listar isso ai então pia")
    print("nomes da piazadinha do minecraft")
    for aluno in turma:
        print(f"nome: {aluno['nome']} | matrícula: {aluno['matricula']} | idade: {aluno['idade']} | curso: {aluno['curso']} | módulo: {aluno['módulo']} | matéria: {aluno['matéria']}")
##_____________________________________________________________________##
##_____________________________________________________________________##
def resumir():
    if len(turma) == 0:
        print("\npia como tu vai fazer o resumo de alunos que nem existem home")
        return
    smi = 0
    mn = turma[0]
    mv = turma[0]
    for aluno in turma:
        smi += aluno["idade"]
    media = smi / len(turma)
    if aluno["idade"] < mn["idade"]:
        mn = aluno
    if aluno["idade"] > mv["idade"]:
        mv = aluno
    print(f"\nta aí o resumo da turma piazote")
    print(f"na turma inteira temos {len(turma)} alunos")
    print(f"ma ta loco pia, tu me acredita que a média de idade da turma foi: {media:.1f} anos")
    print(f"tu me acredita que o {mn['nome']} é o aluno mais novo com {mn['idade']} anos")
    print(f"tu me acredita que o {mv['nome']} é o aluno mais velho com {mv['idade']} anos")
    for mod in range(1, 9):
        cont = 0
        for aluno in turma:
            if aluno["módulo"] == mod:
                cont += 1
        if cont > 0:
            print(f" tu me acredita que o módulo {mod} tem só {cont} alunos")
##_____________________________________________________________________##
##_____________________________________________________________________##
while True:
    op = int(input("Digite a opção desejada: "))
    if op == 0:
        cadastrar()
        print("\npronto, cadastramo teu pia")
        print("atualizamo a turma ai home:", turma)
    elif op == 1:
        procurar()
        print("pronto, percebemo o que aconteceu com teu pia, tá feliz agora?")
    elif op == 2:
        excluir()
        print("pronto, excluimo teu pia, tá feliz agora?")
    elif op == 3:
        alterar()
        print("então tá bom, tudo atualizado por aqui pia")
    elif op == 4:
        listar()
        print("e essa foi toda a piazada da turma")
    elif op == 5:
        resumir()
        print("fahh")
    else:
        print("\nta alucinando pia, essa opção nem existe [ERROR]")

    



