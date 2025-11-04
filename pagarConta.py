import obterDesconto
import obterPreco

def pagarconta(valorConta, nivelMembro):
    totalConta = 0
    for key, value in valorConta.items():
        totalConta += obterPreco.obterPreco(key, value)
    totalConta = obterDesconto.obterDesconto(totalConta, nivelMembro)
    print('O valor total com desconto é R$' + str(totalConta))

