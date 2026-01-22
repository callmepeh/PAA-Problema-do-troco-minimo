import matplotlib.pyplot as plt
import pandas as pd
import os
from recursivo import troco_recursivo
from dinamico import ProbTrocoMin
from utils import medir_recursos, formatar_resultado

def executar_testes():
    S = [1, 3, 4]
    valores = list(range(1, 36)) # Limite para o recursivo não travar
    
    dados = []
    
    print("Iniciando bateria de testes...")
    
    for v in valores:
        # Teste Dinâmico
        res_dp, tempo_dp, mem_dp = medir_recursos(ProbTrocoMin, v, S)
        
        # Teste Recursivo
        res_rec, tempo_rec, mem_rec = medir_recursos(troco_recursivo, v, S)
        
        dados.append({
            "Valor": v,
            "Tempo_Dinamico": tempo_dp,
            "Memoria_Dinamico": mem_dp,
            "Tempo_Recursivo": tempo_rec,
            "Memoria_Recursivo": mem_rec
        })
        
        if v % 5 == 0:
            print(f"Progresso: Valor {v} concluído.")

    df = pd.DataFrame(dados)
    
    # Criar diretório de resultados
    results_dir = os.path.join(os.path.dirname(__file__), '..', 'results')
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)
        
    # 1. Gerar Gráfico de Tempo (Escala Logarítmica)
    plt.figure(figsize=(10, 6))
    plt.plot(df["Valor"], df["Tempo_Recursivo"], label='Recursivo', color='red', marker='o')
    plt.plot(df["Valor"], df["Tempo_Dinamico"], label='Dinâmico', color='blue', marker='s')
    plt.yscale('log')
    plt.xlabel('Valor do Troco (N)')
    plt.ylabel('Tempo de Execução (s) - Escala Log')
    plt.title('Comparação de Tempo: Recursivo vs Dinâmico')
    plt.legend()
    plt.grid(True, which="both", ls="-", alpha=0.5)
    plt.savefig(os.path.join(results_dir, 'grafico_tempo.png'))
    
    # 2. Gerar Gráfico de Memória
    plt.figure(figsize=(10, 6))
    plt.plot(df["Valor"], df["Memoria_Recursivo"], label='Recursivo', color='red', marker='o')
    plt.plot(df["Valor"], df["Memoria_Dinamico"], label='Dinâmico', color='blue', marker='s')
    plt.xlabel('Valor do Troco (N)')
    plt.ylabel('Memória Consumida (KB)')
    plt.title('Comparação de Memória: Recursivo vs Dinâmico')
    plt.legend()
    plt.grid(True)
    plt.savefig(os.path.join(results_dir, 'grafico_memoria.png'))
    
    # 3. Salvar Tabela Comparativa em CSV e Markdown
    tabela_resumo = df[df["Valor"].isin([10, 20, 30, 35])]
    tabela_resumo.to_csv(os.path.join(results_dir, 'tabela_resultados.csv'), index=False)
    
    print("\n" + "="*50)
    print("TABELA RESUMO DE RESULTADOS")
    print("="*50)
    print(tabela_resumo.to_markdown(index=False))
    print("="*50)
    
    print(f"\nGráficos e tabelas salvos na pasta: {results_dir}")

if __name__ == "__main__":
    executar_testes()
