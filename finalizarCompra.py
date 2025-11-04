import pagarConta
import recebeProduto

dadosCompra =recebeProduto.recebeProduto()
nivelMembro = input('Digite o nível do membro: ')
pagarConta.pagarconta(dadosCompra,nivelMembro)