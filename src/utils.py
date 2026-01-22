import time
import psutil
import os

def medir_recursos(funcao, *args, **kwargs):
    """
    Mede o tempo de execução e o pico de memória consumida por uma função.
    Retorna (resultado, tempo, memoria_kb)
    """
    processo = psutil.Process(os.getpid())
    mem_inicial = processo.memory_info().rss
    
    inicio = time.perf_counter()
    resultado = funcao(*args, **kwargs)
    fim = time.perf_counter()
    
    mem_final = processo.memory_info().rss
    
    tempo_execucao = fim - inicio
    # Diferença de memória em KB (garantindo que não seja negativo por variações do SO)
    memoria_consumida = max(0, (mem_final - mem_inicial) / 1024)
    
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
