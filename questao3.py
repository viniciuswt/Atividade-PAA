def lcs(X, Y):
    m = len(X)
    n = len(Y)
    # dp[i][j] armazena o comprimento da LCS de X[0...i-1] e Y[0...j-1]
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Construindo a tabela
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                # Caracteres casam
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # Pega o máximo dos subproblemas
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstrução da LCS (opcional se quiser só o comprimento)
    comprimento_lcs = dp[m][n]
    lcs_str = [""] * comprimento_lcs
    index = comprimento_lcs

    i, j = m, n
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs_str[index - 1] = X[i - 1]
            i -= 1
            j -= 1
            index -= 1
        # Move na direção do maior valor
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
            
    return "".join(lcs_str)

# # Teste:
# X = "AGGTAB"
# Y = "GXTXAYB"
# print(f"LCS: {lcs(X, Y)}") # Saída: GTAB