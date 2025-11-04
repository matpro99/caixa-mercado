def obterDesconto(valorConta, nivelMembro):
    desconto = 0
    if valorConta >= 25:
        if nivelMembro == 'Ouro':
            valorConta = valorConta*0.8
            desconto = 20
        elif nivelMembro == 'Prata':
            valorConta = valorConta*0.9
            desconto = 10
        elif nivelMembro == 'Bronze':
            valorConta = valorConta*0.95
            desconto = 5
        print(str(desconto)+'% de desconto aplicado para o nível'+nivelMembro+', resultando no total de: R$ '+str(valorConta))
    else:
        print('Sem desconto para compras abaixo de R$ 25,00')
    return valorConta