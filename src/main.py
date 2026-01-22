import matplotlib.pyplot as plt
import pandas as pd
import os
from recursivo import troco_recursivo
from dinamico import ProbTrocoMin
from utils import medir_recursos

def troco_guloso(N, S):
    """
    Resolve o problema do troco usando uma abordagem gulosa.
    Nota: Nem sempre encontra a solução ótima para qualquer conjunto de moedas.
    """
    moedas_ordenadas = sorted(S, reverse=True)
    qtd_moedas = 0
    for moeda in moedas_ordenadas:
        while N >= moeda:
            N -= moeda
            qtd_moedas += 1
    return qtd_moedas if N == 0 else float('inf')

def executar_testes():
    S = [1, 3, 4]
    # Aumentamos um pouco o range para ver melhor a curva, 
    # mas mantemos o limite para o recursivo.
    valores = list(range(1, 36)) 
    
    dados = []
    
    print("Iniciando bateria de testes...")
    
    for v in valores:
        # Teste Dinâmico
        res_dp, tempo_dp, mem_dp = medir_recursos(ProbTrocoMin, v, S)
        
        # Teste Recursivo
        res_rec, tempo_rec, mem_rec = medir_recursos(troco_recursivo, v, S)

        # Teste Guloso
        res_gul, tempo_gul, mem_gul = medir_recursos(troco_guloso, v, S)
        
        dados.append({
            "Valor": v,
            "Tempo_Dinamico": tempo_dp,
            "Memoria_Dinamico": mem_dp,
            "Resultado_Dinamico": res_dp,
            "Tempo_Recursivo": tempo_rec,
            "Memoria_Recursivo": mem_rec,
            "Resultado_Recursivo": res_rec,
            "Tempo_Guloso": tempo_gul,
            "Memoria_Guloso": mem_gul,
            "Resultado_Guloso": res_gul
        })
        
        if v % 5 == 0:
            print(f"Progresso: Valor {v} concluído.")

    df = pd.DataFrame(dados)
    
    # Criar diretório de resultados
    results_dir = os.path.join(os.path.dirname(__file__), '..', 'results')
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)
        
    # 1. Gerar Gráfico de Tempo (Escala Logarítmica)
    plt.figure(figsize=(12, 7))
    plt.plot(df["Valor"], df["Tempo_Recursivo"], label='Recursivo', color='red', marker='o', linestyle='-')
    plt.plot(df["Valor"], df["Tempo_Dinamico"], label='Dinâmico', color='blue', marker='s', linestyle='--')
    plt.plot(df["Valor"], df["Tempo_Guloso"], label='Guloso', color='green', marker='^', linestyle=':')
    plt.yscale('log')
    plt.xlabel('Valor do Troco (N)')
    plt.ylabel('Tempo de Execução (s) - Escala Log')
    plt.title('Comparação de Tempo: Recursivo vs Dinâmico vs Guloso')
    plt.legend()
    plt.grid(True, which="both", ls="-", alpha=0.5)
    plt.savefig(os.path.join(results_dir, 'grafico_tempo.png'))
    plt.close()
    
    # 2. Gerar Gráfico de Memória
    plt.figure(figsize=(12, 7))
    plt.plot(df["Valor"], df["Memoria_Recursivo"], label='Recursivo', color='red', marker='o', linestyle='-')
    plt.plot(df["Valor"], df["Memoria_Dinamico"], label='Dinâmico', color='blue', marker='s', linestyle='--')
    plt.plot(df["Valor"], df["Memoria_Guloso"], label='Guloso', color='green', marker='^', linestyle=':')
    plt.xlabel('Valor do Troco (N)')
    plt.ylabel('Pico de Memória Consumida (KB)')
    plt.title('Comparação de Memória: Recursivo vs Dinâmico vs Guloso')
    plt.legend()
    plt.grid(True)
    plt.savefig(os.path.join(results_dir, 'grafico_memoria.png'))
    plt.close()
    
    # 3. Salvar Tabela Comparativa
    tabela_resumo = df[df["Valor"].isin([10, 20, 30, 35])]
    tabela_resumo.to_csv(os.path.join(results_dir, 'tabela_resultados.csv'), index=False)
    
    print("\n" + "="*80)
    print("TABELA RESUMO DE RESULTADOS (AMOSTRA)")
    print("="*80)
    # Selecionando colunas principais para o print
    colunas_print = ["Valor", "Resultado_Dinamico", "Resultado_Guloso", "Tempo_Dinamico", "Tempo_Recursivo"]
    print(tabela_resumo[colunas_print].to_markdown(index=False))
    print("="*80)
    
    # Verificar se o guloso falhou em algum caso (S=[1,3,4], para N=6, Ótimo=2 (3+3), Guloso=3 (4+1+1))
    falhas_guloso = df[df["Resultado_Dinamico"] != df["Resultado_Guloso"]]
    if not falhas_guloso.empty:
        print("\nNota: O algoritmo guloso não encontrou a solução ótima nos seguintes valores:")
        print(falhas_guloso[["Valor", "Resultado_Dinamico", "Resultado_Guloso"]].head().to_markdown(index=False))

    print(f"\nGráficos e tabelas salvos na pasta: {os.path.abspath(results_dir)}")

if __name__ == "__main__":
    executar_testes()
