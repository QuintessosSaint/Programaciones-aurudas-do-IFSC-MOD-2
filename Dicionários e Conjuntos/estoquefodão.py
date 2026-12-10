estoquefodão = {"batata_assada" : 10, "queijo" : 10, "leonardo_assado" : 3}
estoquefodão["salame"] = 7
estoquefodão["queijo"] = 8
print(estoquefodão)
product1 = input("o que você procura fool: ")
if product1 in estoquefodão:
    print (f"ma é claro que temos pia, mas só vai ter {estoquefodão[product1]} hoje")
else:
        print ("mas tu é loco pia, você vem na minha mercearia pedir ISSO!?")
rem = estoquefodão.pop ("leonardo_assado")
print (f"pia tu acredita que acabamo de vender o último leonardo assado do dia? bem, só fazemos {rem} por dia mesmo")
somat = sum(estoquefodão.values())
print(f"olha pia, em tudo agora hoje no estoque nois vai ter só {somat} coisas")
for product2 in estoquefodão:
    print(f"{product2}: {estoquefodão[product2]}")