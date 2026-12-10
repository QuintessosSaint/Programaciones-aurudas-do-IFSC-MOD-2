alunos = {"Aluno1", "Aluno2", "Aluno3", "Aluno4"}
print("Turma de alunos:", alunos)
LCursos = ["Java", "JavaScript", "Python", "Resenha", "Eletrônica"]
cursos = set()
for curso in LCursos:
    cursos.add(curso)
print("aí ó os curso pia:", cursos)
materias = {"Portugas", "Programação", "EF", "História"}
materias_iniciais = {"Matemática", "Programação", "Física", "História"}
print("ó, esses pia inicialmente tinham como matéria favorita: ", materias)
materias.discard("História")
print("e aí nois tiramo história do curso né pia pra economizar nos professor, e ficou assim':", materias)
print("\nentão vamo comparar os sets piazão")
print("aí ó as matéria inicial:", materias_iniciais)
print("aí ó as matéria atual:", materias)
print("aí ó pia a comparação 1:", materias | materias_iniciais)
print("aí ó pia a comparação 2:", materias & materias_iniciais)
print("aí ó pia a comparação 3:", materias_iniciais - materias)