m = []
somap = 0
somasec = 0
for i in range(3):
    ln = []
    for j in range(3):
        val = int(input(f"bão pia, diga ai os valor das posição [{i}][{j}]: "))
        ln.append(val)
    m.append(ln)
print("aí ó a matriz original pia")
for ln in m:
    print(ln)
print("vamo buscar o valor então piazote")
i = int(input("em qual linha tu vai procurar home: "))
j = int(input("em qual coluna tu vai procurar home: "))
print(f"O valor na posição [{i}][{j}] é: {m[i][j]}")
print("então tu é um ingrato e quer mudar o valor? ma ta loco")
i = int(input("qual a linha que tu vai mudar piazote: "))
j = int(input("qual a coluna que tu vai mudar piazote): "))
nval = int(input("qual o valor novo em pia: "))
m[i][j] = nval
print("aí ó pia a matriz depois de tu mudar e ferrar com tudo:")
for ln in m:
    print(ln)
print("mas isso aí tá muita coisa home, vamo deletar uma posição aí")
i = int(input("qual linha nois vai matar em pia: "))
j = int(input("qual coluna nois vai matar em pia: "))
m[i][j] = None

print("aí ó o que aconteceu depois que tu matou isso pia:")
for ln in m:
    print(ln)
for i in range(3):
    if m[i][i] is not None:
        somap += m[i][i]
    if m[i][2 - i] is not None:
        somasec += m[i][2 - i]
print("\naí ó pia a soma das diagonais")
print(f"aí a soma da diagonal principal home: {somap}")
print(f"e aqui a soma da diagonal secundária piazote: {somasec}")