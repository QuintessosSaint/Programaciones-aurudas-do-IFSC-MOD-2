
num = []
num.append(5)
num.append(125)
num.append(625)
num.append(1024)
num.append(25)
procura = int(input("diz ai piazote oq tu quer procurar ai\n"))
if procura in num:
    print("ai ó piazote o numero {procura} é: {num.index(procura)}")
else:
    print("ma esse bebeu memo,esse número nem existe pia\n")
if 625 in num:
    num.remove(625)
print("aí ó a lista final", num)