from recursivo import troco_recursivo
from dinamico import troco_dinamico
from utils import medir_tempo, formatar_resultado

def main():
    # Configurações do problema
    moedas = [1, 5, 10, 25]
    valor = 30
    
    print("Iniciando Comparação do Problema do Troco Mínimo")
    
    # Execução Recursiva
    # Nota: Para valores grandes, a recursão pura será muito lenta
    if valor <= 40:  # Limite de segurança para evitar travamentos
        res_rec, tempo_rec = medir_tempo(troco_recursivo, moedas, valor)
        formatar_resultado("Recursivo Puro", valor, moedas, res_rec, tempo_rec)
    else:
        print(f"\nValor {valor} muito alto para o método recursivo puro.")

    # Execução Programação Dinâmica
    res_dp, tempo_dp = medir_tempo(troco_dinamico, moedas, valor)
    formatar_resultado("Programação Dinâmica", valor, moedas, res_dp, tempo_dp)

if __name__ == "__main__":
    main()
