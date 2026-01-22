import matplotlib.pyplot as plt
import os
from recursivo import troco_recursivo
from dinamico import ProbTrocoMin
from utils import medir_tempo

def rodar_benchmark():
    S = [1, 3, 4]
    valores = list(range(1, 36)) # Até 35 para o recursivo aguentar
    tempos_recursivo = []
    tempos_dinamico = []

    print("Iniciando benchmark para geração de gráficos...")
    for v in valores:
        _, t_rec = medir_tempo(troco_recursivo, v, S)
        _, t_dp = medir_tempo(ProbTrocoMin, v, S)
        tempos_recursivo.append(t_rec)
        tempos_dinamico.append(t_dp)
        if v % 5 == 0:
            print(f"Progresso: Valor {v} concluído.")

    # Criar diretório de resultados se não existir
    results_dir = os.path.join(os.path.dirname(__file__), '..', 'results')
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)

    # Gráfico 1: Comparação Direta
    plt.figure(figsize=(12, 6))
    plt.plot(valores, tempos_recursivo, label='Recursivo Puro', color='red', marker='o', markersize=4)
    plt.plot(valores, tempos_dinamico, label='Dinâmico (ProbTrocoMin)', color='blue', marker='s', markersize=4)
    plt.yscale('log') # Escala logarítmica para ver ambos claramente
    plt.xlabel('Valor do Troco (N)')
    plt.ylabel('Tempo de Execução (s) - Escala Log')
    plt.title('Desempenho: Recursivo vs Dinâmico (Escala Logarítmica)')
    plt.legend()
    plt.grid(True, which="both", ls="-", alpha=0.5)
    
    graph_path = os.path.join(results_dir, 'comparativo_desempenho.png')
    plt.savefig(graph_path)
    print(f"Gráfico salvo em: {graph_path}")

    # Gráfico 2: Apenas Dinâmico (Escala Linear)
    plt.figure(figsize=(12, 6))
    plt.plot(valores, tempos_dinamico, label='Dinâmico (ProbTrocoMin)', color='blue', marker='s')
    plt.xlabel('Valor do Troco (N)')
    plt.ylabel('Tempo de Execução (s)')
    plt.title('Desempenho do Algoritmo Dinâmico (Escala Linear)')
    plt.legend()
    plt.grid(True)
    
    graph_path_dp = os.path.join(results_dir, 'desempenho_dinamico.png')
    plt.savefig(graph_path_dp)
    print(f"Gráfico salvo em: {graph_path_dp}")

if __name__ == "__main__":
    rodar_benchmark()
