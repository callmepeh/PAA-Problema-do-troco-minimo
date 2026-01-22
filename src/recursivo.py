def troco_recursivo(N, S):
    """
    Resolve o problema do troco mínimo usando recursão pura.
    N: Valor do troco (int)
    S: Lista de moedas (list)
    """
    # Caso base: se o valor for 0, não precisamos de moedas
    if N == 0:
        return 0
    
    # Inicializa o resultado como infinito
    resultado = float('inf')
    
    # Tenta cada moeda que seja menor ou igual ao valor restante
    for moeda in S:
        if moeda <= N:
            sub_resultado = troco_recursivo(N - moeda, S)
            
            # Se a chamada recursiva encontrou uma solução válida
            if sub_resultado != float('inf'):
                resultado = min(resultado, sub_resultado + 1)
                
    return resultado

if __name__ == "__main__":
    # Teste simples
    N = 10
    S = [1, 3, 4]
    print(f"Valor: {N}, Moedas: {S}")
    print(f"Resultado (Recursivo): {troco_recursivo(N, S)}")
