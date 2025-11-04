def obterPreco(produto, quantidade):
    dadosPrecos = {
        'Biscoito':3,
        "Frango":5,
        "Peixe":3,
        "Ovo":1,
        "Coca":2,
        "Pão":2,
        "Maçã":3,
        'Cebola':3
    }
    subtototal = dadosPrecos[produto]*quantidade
    print(produto+'$'+str(dadosPrecos[produto])+'x'+str(quantidade)+'='+str(subtototal))
    return subtototal