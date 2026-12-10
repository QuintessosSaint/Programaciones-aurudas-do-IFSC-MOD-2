aluno={"nome": "Josué", "Idade": 16, "turma": "MOD 2 TDS"}
with open("aluno.txt", "a", encoding="utf-8") as arquivo:
    for chave, valor in aluno.items():
        arquivo.write(f"{chave}: {valor}\n)