"""
    programa01 - 
    prof - Karython
    Turma - 2º Desenvolvimento de Sistemas

    Sistema de sisteios 1.0
"""
import random

lista_nomes = ['Lucas Andrade', 'Mariana Vasconcelos', 'Rafael Monteiro', 'Camila Duarte'
, 'Felipe Nogueira', 'Juliana Tavares', 'Bruno Figueiredo', 'Larissa Barros', 'Diego Carvalho', 
'Renata Pacheco', 'Gustavo Rezende', 'Patrícia Moura', 'Eduardo Bastos', 'Fernanda Queiroz', 
'Marcelo Peixoto', 'Aline Guimarães', 'Rodrigo Sampaio', 'Vanessa Coutinho', 'Thiago Lacerda', 
'Bianca Freitas', 'Marcelo Costa', 'Matheus Fernandes', 'Silvio José', 'José Vitor', 'Davi Alburqueque', 
'Lucio costa', 'Resendinha', 'Bianca', 'Sophia', 'Jossue Braga']

nome_soteado = random.choice(lista_nomes)

lista_sorteados = []
sorteados = 0
while sorteados < 5:
    nome_soteado = random.choice(lista_nomes)
    print(f'Sorteado: {nome_soteado}')
    lista_sorteados.append(nome_soteado)

    print(f'lista atualizada {len(lista_nomes)}')

    lista_nomes.remove(nome_soteado)

    print(f'lista atualizada {len(lista_nomes)}')

    sorteados +=1
print("Fim do programa")