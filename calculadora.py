# Minha primeira Calculadora de Lucro iFood
prato = input("Qual o nome do prato? ")
venda = float(input("Preço de venda no iFood: ").replace(',', '.'))
custo = float(input("Custo de produção: "))
custo_embalagem = float(input("Custo da embalagem: "))

# A conta: Preço de venda menos a taxa (23%) menos o custo
taxa_ifood = venda * 0.23
lucro = venda - taxa_ifood - custo - custo_embalagem

print(f"No prato {prato}, o seu lucro real é de R$ {lucro:.2f}")
