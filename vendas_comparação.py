produtos = ['iphone', 'galaxy', 'ipad', 'tv', 'máquina de café', 'kindle', 'geladeira', 'adega', 'notebook dell', 'notebook hp', 'notebook asus', 'microsoft surface', 'webcam', 'caixa de som', 'microfone', 'câmera canon']
vendas2019 = [558147,712350,573823,405252,718654,531580,973139,892292,422760,154753,887061,438508,237467,489705,328311,591120]
vendas2020 = [951642,244295,26964,787604,867660,78830,710331,646016,694913,539704,324831,667179,295633,725316,644622,994303]

print("--- Relatório de Crescimento de Vendas (2019 vs 2020) ---\n")
 
for i, produto in enumerate(produtos):
    
   
    venda19 = vendas2019[i]
    venda20 = vendas2020[i]
    
    if venda20 > venda19:
        
        
        crescimento = (venda20 / venda19) - 1
        
        
        print(f"{produto.upper()}")
        print(f"Vendas 2019: {venda19:,}")
        print(f"Vendas 2020: {venda20:,}")
        print(f"Crescimento: {crescimento:.1%}\n")