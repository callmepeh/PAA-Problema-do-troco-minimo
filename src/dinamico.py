def ProbTrocoMin(N, S):
    """
    Resolve o problema do troco mínimo usando Programação Dinâmica.
    """
    Opt = [0] * (N + 1)
    numMoedasDisp = len(S)

    for i in range(1, N + 1):
        smallest = float("inf")
        for j in range(numMoedasDisp):
            if S[j] <= i:
                smallest = min(smallest, Opt[i - S[j]])
        Opt[i] = 1 + smallest

    return Opt[N]

if __name__ == "__main__":
    # Teste fornecido pelo usuário
    N = 20
    S = [1, 3, 4]
    resultado = ProbTrocoMin(N, S)
    print(f"Valor: {N}, Moedas: {S}")
    print(f"Resultado: {resultado}")
