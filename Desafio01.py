# Solicitando Nome de Uusario 
Nome_Usuario = input("Informe o seu nome: ")

# Solicitando o Salário Mensal
Salario_Mensal = float(input("Informe seu salário: "))

# Bonus Recebido
Bonus_Recebido = float(input("Informe seu bônus recebido "))

# Constante Bonus
Constante_Bonus = 1000

# Calculo do valor do Bonus 
Valor_do_bonus = Constante_Bonus + Salario_Mensal * Bonus_Recebido

print(f"O usuário {Nome_Usuario} possui o bonus de {Valor_do_bonus}")


