def converter_moedas(valor: float, moeda_origem: str, moeda_destino: str) -> float:
    """
    Função principal que recebe o valor e as moedas, e retorna o valor convertido.
    """
    # Garantir que as letras fiquem maiúsculas para o if não falhar
    origem = moeda_origem.upper()
    destino = moeda_destino.upper()
    
    # Se a moeda de origem e destino forem iguais, não precisa converter
    if origem == destino:
        return valor
    
    # --- LOGICA DE CONVERSÃO ---
    
    # 1. Se a origem for REAL (BRL)
    if origem == 'BRL':
        if destino == 'USD':
            return valor / 5.00  # 1 Dolar = 5 Reais
        elif destino == 'EUR':
            return valor / 5.40  # 1 Euro = 5.40 Reais
        else:
            return 0.0           # Moeda não suportada
        
   # 2. Se a origem for Dólar (USD)
   
    elif origem == 'USD':
       if destino == 'BRL':
           return valor * 5.00
       elif destino == 'EUR':
           return valor * 0.93
       else:
           return 0.0 
       
    # 3. Se a origem for EURO (EUR)   
    
    elif origem == 'EUR':
       if destino == 'BRL':
           return valor * 5.40
       elif destino == 'USD':
           return valor * 0.93
       else:
           return 0.0         
    
    # 4. Se o usuario digitar uma moeda que não existe nonosso sistema
    else:
        return 0.0
        