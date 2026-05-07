
lista_nomes = ['Lucas Andrade', 'Mariana Vasconcelos', 'Rafael Monteiro', 'Camila Duarte'
, 'Felipe Nogueira', 'Juliana Tavares', 'Bruno Figueiredo', 'Larissa Barros', 'Diego Carvalho', 
'Renata Pacheco', 'Gustavo Rezende', 'Patrícia Moura', 'Eduardo Bastos', 'Fernanda Queiroz', 
'Marcelo Peixoto', 'Aline Guimarães', 'Rodrigo Sampaio', 'Vanessa Coutinho', 'Thiago Lacerda', 
'Bianca Freitas', 'Marcelo Costa', 'Matheus Fernandes', 'Silvio José', 'José Vitor', 'Davi Alburqueque', 
'Lucio costa', 'Resendinha', 'Bianca', 'Sophia', 'Jossue Braga']

for i, nome in enumerate(lista_nomes):
    print(f'{i+1} º {nome}')

nome_buscar = input("Digite um nome para buscar: ").title()

if nome_buscar in lista_nomes:
    print("Usuario encontrado!")