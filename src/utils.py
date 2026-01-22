import time
import tracemalloc
import os

def medir_recursos(funcao, *args, **kwargs):
    """
    Mede o tempo de execução e o pico de memória consumida por uma função.
    Retorna (resultado, tempo, memoria_kb)
    """
    tracemalloc.start()
    
    inicio = time.perf_counter()
    resultado = funcao(*args, **kwargs)
    fim = time.perf_counter()
    
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    tempo_execucao = fim - inicio
    # Pico de memória em KB
    memoria_consumida = peak / 1024
    
    return resultado, tempo_execucao, memoria_consumida

def formatar_resultado(metodo, valor, moedas, resultado, tempo, memoria):
    """
    Formata a saída dos resultados no terminal.
    """
    print("-" * 40)
    print(f"Método: {metodo}")
    print(f"Valor: {valor} | Moedas: {moedas}")
    print(f"Resultado: {resultado} moedas")
    print(f"Tempo: {tempo:.6f} s")
    print(f"Memória: {memoria:.2f} KB")
    print("-" * 40)
