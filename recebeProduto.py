def recebeProduto():
     dadosCompra = {}
     detProduto = True
     while detProduto:
          detalhe = input('Digite A para adicionar um produto e S para sair: ')
          if detalhe == 'A':
               produto = input('Digite o nome do produto: ')
               quantidade = int(input('Digite a quantidade: '))
               dadosCompra.update({produto: quantidade})
          elif detalhe == 'S':
               detProduto = False
          else:
               print('Opção inválida, tente novamente.')
     return dadosCompra
