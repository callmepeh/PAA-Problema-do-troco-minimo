def ProbTrocoMin(N, S):
    Opt = [0] * (N + 1)
    numMoedasDisp = len(S)

    for i in range(1, N + 1):
        smallest = float("inf")
        for j in range(numMoedasDisp):
            if S[j] <= i:
                smallest = min(smallest, Opt[i - S[j]])
        Opt[i] = 1 + smallest

    return Opt[N]

#teste
N = 20
S = [1, 3, 4]

resultado = ProbTrocoMin(N, S)
print(resultado)
