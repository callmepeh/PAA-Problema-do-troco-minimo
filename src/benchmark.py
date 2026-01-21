import matplotlib.pyplot as plt
from recursivo import troco_recursivo
from dinamico import troco_dinamico
from utils import medir_tempo

def rodar_benchmark():
    moedas = [1, 5, 10, 25]
    valores = list(range(1, 31))
    tempos_recursivo = []
    tempos_dinamico = []

    print("Rodando benchmark...")
    for v in valores:
        _, t_rec = medir_tempo(troco_recursivo, moedas, v)
        _, t_dp = medir_tempo(troco_dinamico, moedas, v)
        tempos_recursivo.append(t_rec)
        tempos_dinamico.append(t_dp)
        print(f"Valor {v} concluído.")

    plt.figure(figsize=(10, 6))
    plt.plot(valores, tempos_recursivo, label='Recursivo Puro', marker='o')
    plt.plot(valores, tempos_dinamico, label='Programação Dinâmica', marker='s')
    plt.xlabel('Valor do Troco')
    plt.ylabel('Tempo de Execução (s)')
    plt.title('Comparação de Desempenho: Recursivo vs Dinâmico')
    plt.legend()
    plt.grid(True)
    plt.savefig('benchmark_results.png')
    print("Benchmark concluído. Gráfico salvo como 'benchmark_results.png'.")

if __name__ == "__main__":
    rodar_benchmark()
