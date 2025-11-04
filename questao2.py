def corresponde_padrao(texto, padrao):
    m = len(texto)
    n = len(padrao)

    # dp[i][j] = Verdadeiro se P[0...j-1] casa com um SUFIXO de T[0...i-1]
    dp = [[False] * (n + 1) for _ in range(m + 1)]

    # Padrão vazio casa com tudo
    for i in range(m + 1):
        dp[i][0] = True

    # Texto vazio
    for j in range(1, n + 1):
        if padrao[j - 1] == '#':
            dp[0][j] = dp[0][j - 1] # '#' casa com zero chars

    # Preenchendo a tabela DP
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            char_p = padrao[j - 1]

            if char_p == '#':
                # '#' casa com 0 chars (dp[i][j-1]) OU 
                # '#' casa com 1+ chars (dp[i-1][j])
                dp[i][j] = dp[i][j - 1] or dp[i - 1][j]
            
            elif texto[i - 1] == char_p:
                dp[i][j] = dp[i - 1][j - 1]
            
            # else: dp[i][j] já é Falso por padrão

    # Verifica se o padrão P (coluna n) casou em algum ponto (qualquer linha i)
    for i in range(m + 1):
        if dp[i][n]:
            return True
            
    return False