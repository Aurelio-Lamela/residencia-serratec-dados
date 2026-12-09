funcionario = ( ("Ana",5000),
("Cristina", 9000),
("Arthur", 3500)
)
total = 0
for f in funcionario:
    print(f"Nome: {f[0]}, Salário: {f[1]}")
    total += f[1]   
    print(f"Total de salários: {total}")
    

