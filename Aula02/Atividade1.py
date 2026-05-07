"""
Desenvolva um sistema que peça ao usuario o seu nome, data de nascimento, peso e altura.
Formate a saída para aparecer a tela do usuario: Olá (nome_informado), seja breve bem vindo ao sistema python
Aqui estão suas informações:
    data de nascimento:
    altura:
    peso:
"""

nome =str(input("Digite o sue nome? "))
data =str(input("Digite a sua data de nascimemnto? "))
altura =float(input("Digite a sua altura atual? "))
peso =float(input("Digite o sue peso? "))

print("Olá", nome,"seja bem vindo ao sistema python, aqui estão as suas informações:\n")
print("Nome-->",nome)
print("Nasciento-->",data)
print("Altura-->",altura)
print("Peso-->",peso)
