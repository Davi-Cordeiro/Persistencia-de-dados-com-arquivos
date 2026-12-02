import csv 

with open('dados.csv', 'w') as f:
    escritor = csv.write(f)
    escritor.writerow(['nome', 'idade'])