#variaveis
somaidade = 0
médiadeidade = 0
maioridadehomem = 0
nomedohomemmaisvelho = ''
totmulher20 = 0
# laço, estrutura de repetição
for pessoas in range(1, 5):
    print(' ------ {}ª PESSOA ------'.format(pessoas))
    nome = input(f'Digite o nome da {pessoas}º: ')
    idade = int(input(f'Digite a idade da {pessoas}º: '))
    sexo = input(f'Qual é o sexo da {pessoas}º: [M/F] ')

    #calculo da média de idade do grupo
    somaidade += idade
    médiadeidade = somaidade / 4
    # calculando qual é o homem mais velho
    if pessoas == 1 and sexo in 'Mm':
        maioridadehomem = idade
        nomedohomemmaisvelho = nome
        
    if sexo in 'Mm' and idade > maioridadehomem:
        maioridadehomem = idade
        nomedohomemmaisvelho = nome
    # calculando quantas mulheres com menos de 20 anos
    if sexo in 'Ff' and idade < 20:
        totmulher20 += 1
print() #linha em branco
print('O homem mais velhor tem {} anos e se chama {}.'.format(maioridadehomem, nomedohomemmaisvelho))
print('A média de idade do grupo é {}'.format(médiadeidade))
print('Neste grupo tem {} mulheres com menos de 20 anos'.format(totmulher20))