def troco_recursivo(moedas, valor):
    """
    Resolve o problema do troco mínimo usando recursão pura.
    
    Args:
        moedas (list): Lista com os valores das moedas disponíveis.
        valor (int): O valor total do troco desejado.
        
    Returns:
        int: O número mínimo de moedas necessário. Retorna infinito se não for possível.
    """
    # Caso base: se o valor for 0, não precisamos de moedas
    if valor == 0:
        return 0
    
    # Inicializa o resultado como infinito
    resultado = float('inf')
    
    # Tenta cada moeda que seja menor ou igual ao valor restante
    for moeda in moedas:
        if moeda <= valor:
            sub_resultado = troco_recursivo(moedas, valor - moeda)
            
            # Se a chamada recursiva encontrou uma solução válida
            if sub_resultado != float('inf'):
                resultado = min(resultado, sub_resultado + 1)
                
    return resultado

if __name__ == "__main__":
    # Exemplo de teste
    moedas_disponiveis = [1, 5, 10, 25]
    valor_troco = 30
    print(f"Moedas: {moedas_disponiveis}")
    print(f"Valor: {valor_troco}")
    print(f"Mínimo de moedas (Recursivo): {troco_recursivo(moedas_disponiveis, valor_troco)}")
