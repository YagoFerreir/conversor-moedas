from core.logic import converter_moedas

def iniciar_sistema():
    print("-" * 40)
    print("🌍 CONVERSOR DE MOEDAS GLOBAL 🌍")
    print("-" * 40)
    
    try:
        # 1. Coleta os dados do usuario
        valor_str = input("Digite o valor a ser convertido: ")
        valor = float(valor_str.replace(',', '.')) # Aceita virgula ou ponto
        
        origem = input("Moeda de origem (EX: BRL, USD, EUR): ").strip()
        destino = input("Moeda de destino (EX: BRL, USD, EUR): ").strip()
        
        # 2. Chama a inteligencia do sistema que eu construi
        resultado = converter_moedas(valor, origem, destino)
        
        # 3. Exibe o resultado ou erro
        if resultado > 0.0:
            print(f"\n✅ SUCESSO: {origem.upper()} {valor:.2f} equivale a {destino.upper()} {resultado:.2f}\n")
        else:
            print("\n⚠️ ERRO: Conversão não suportada ou código de moeda inválido.\n")
            
    except ValueError:
        print("\n❌ ERRO CRÍTICO: Por favor, insira apenas números válidos para o valor.\n")

# Padrão para garantir que o script só execute se chamado diretamente
if __name__ == "__main__":
    iniciar_sistema()        