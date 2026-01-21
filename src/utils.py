import time

def medir_tempo(funcao, *args, **kwargs):
    """
    Mede o tempo de execução de uma função.
    """
    inicio = time.time()
    resultado = funcao(*args, **kwargs)
    fim = time.time()
    tempo_execucao = fim - inicio
    return resultado, tempo_execucao

def formatar_resultado(metodo, valor, moedas, resultado, tempo):
    """
    Formata a saída dos resultados.
    """
    print("-" * 30)
    print(f"Método: {metodo}")
    print(f"Valor do Troco: {valor}")
    print(f"Moedas Disponíveis: {moedas}")
    print(f"Resultado: {resultado} moedas")
    print(f"Tempo de Execução: {tempo:.6f} segundos")
    print("-" * 30)
