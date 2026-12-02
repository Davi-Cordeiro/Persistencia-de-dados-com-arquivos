import csv

alunos_e_notas = [['Jose', 5], ['Davi', 10]]

passou = []

for alunos in alunos_e_notas:
    if alunos[1] >= 7:
        passou.append(alunos) 

print(passou)

# with open('dados.csv', 'w', newline='', encoding='utf-8') as arquivo:
#     escritor = csv.writer(arquivo)
#     escritor.writerow(alunos_e_notas)