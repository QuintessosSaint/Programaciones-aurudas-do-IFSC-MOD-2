num = []
num.append(int(input("Digite o primeiro numero pia: ")))
num.insert(0, int(input("Digite o segundo numero pia: ")))
num.append(int(input("Digite o terceiro numero pia: ")))
num.insert(1, int(input("Digite o quarto numero pia: ")))
num.append(int(input("Digite o quinto numero pia: ")))
print("aí ó pia", num)
procura = int(input("diz ai piazote oq tu quer procurar ai\n"))
if procura in num:
  print(f"ai ó piazote o indice do numero {procura} é: {num.index(procura)}")
else:
  print("ma esse bebeu memo, esse número nem existe pia\n")
print(f"\naí ó antes de nós matar esse piazote essa era a lista {num}")
valor_remover = int(input("qual valor tu quer matar pia? "))
if valor_remover in num:
  pos = num.index(valor_remover)
  print(f"ma ta loco pia, o valor {valor_remover} tá lá no índice {pos}")
  rem = num.pop(pos)  
  print(f"tu cortou fora o valor {rem}")
  print("aí ó o que sobrou pra vc piazote", num)
else:
  print("ma esse bebeu memo, esse valor nem existe na lista pia! excluimo nada")