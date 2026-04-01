



horas_trabalhadas = float(input("Digite a quantidade de horas trabalhadas: "))
valor_da_hora = float(input("Digite o valor da hora trabalhada: R$ "))


salario_bruto = horas_trabalhadas * valor_da_hora

 
print("-" * 30)
print(f"Total de horas: {horas_trabalhadas}h")
print(f"Valor por hora: R$ {valor_da_hora:.2f}")
print(f"O salário final é: R$ {salario_bruto:.2f}")
print("-" * 30)