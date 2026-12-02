nome = input('digite seu nome: ')
idade = input('digite sua idade:' )

with open('input_data.txt', 'w') as f:
    f.write(f'Nome: {nome}\n')
    f.write(f'Idade: {idade}\n')