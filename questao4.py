import math
INF = math.inf
def calcular_limite(matriz_adj, N, caminho_parcial):
    
    limite = 0
    visitados = set(caminho_parcial)
    
    # Para cada nó no grafo
    for i in range(N):
        min_aresta = INF
        
        if i in visitados and i != caminho_parcial[-1]:
             # Nó já visitado (exceto o último): 
             # Aresta já está no 'custo_atual' (que será somado depois)
             # Para o bound, podemos usar a aresta real do caminho
             idx_no = caminho_parcial.index(i)
             if idx_no < len(caminho_parcial) - 1:
                 min_aresta = matriz_adj[i][caminho_parcial[idx_no + 1]]
             else:
                 # É o penúltimo nó, falta a aresta para o último
                 min_aresta = matriz_adj[i][caminho_parcial[-1]]
        elif i == caminho_parcial[-1]:
            # Último nó do caminho: procura aresta min para um NÃO visitado
            for j in range(N):
                if j not in visitados:
                    min_aresta = min(min_aresta, matriz_adj[i][j])
            if min_aresta == INF: # Se não há não visitados, volta ao início
                 min_aresta = matriz_adj[i][0]
        else:
            # Nó ainda não visitado: procura aresta min para qualquer outro nó
            # (incluindo o início 0)
            for j in range(N):
                if i != j:
                    min_aresta = min(min_aresta, matriz_adj[i][j])

        if min_aresta == INF:
            return INF # Caminho impossível
        
        limite += min_aresta
        
    return limite


def tsp_bb_recursivo(matriz_adj, N, melhor_custo, caminho_atual, custo_atual):
    
    # Se todos os nós foram visitados
    if len(caminho_atual) == N:
        custo_volta_inicio = matriz_adj[caminho_atual[-1]][0]
        
        if custo_volta_inicio != INF:
            custo_final = custo_atual + custo_volta_inicio
            
            if custo_final < melhor_custo[0]:
                melhor_custo[0] = custo_final
                melhor_custo[1] = caminho_atual + [0]
        return
    
    limite = custo_atual
    ultimo_no = caminho_atual[-1]
    visitados = set(caminho_atual)

    # Aresta min saindo do último nó para um não visitado
    min_saindo = INF
    for j in range(N):
        if j not in visitados:
            min_saindo = min(min_saindo, matriz_adj[ultimo_no][j])
    limite += min_saindo if min_saindo != INF else matriz_adj[ultimo_no][0]

    # Aresta min saindo de cada não visitado
    for i in range(N):
        if i not in visitados:
            min_i = INF
            for j in range(N):
                if i != j and (j == 0 or j not in visitados):
                     min_i = min(min_i, matriz_adj[i][j])
            limite += min_i if min_i != INF else 0

    if limite >= melhor_custo[0]:
        return # Poda

    # Branch (Ramificação)
    for v in range(N):
        if v not in visitados:
            custo_aresta = matriz_adj[caminho_atual[-1]][v]
            
            if custo_aresta != INF:
                caminho_atual.append(v)
                
                tsp_bb_recursivo(
                    matriz_adj, N, melhor_custo, 
                    caminho_atual, custo_atual + custo_aresta
                )
                
                # Backtrack
                caminho_atual.pop()

def resolver_tsp_levitin_bb(matriz_adj):
    N = len(matriz_adj)
    if N == 0:
        return 0, []

    # [custo, caminho]
    melhor_custo = [INF, []]
    
    # Começa no nó 0
    caminho_atual = [0]
    custo_atual = 0
    
    tsp_bb_recursivo(matriz_adj, N, melhor_custo, caminho_atual, custo_atual)
    
    return melhor_custo[0], melhor_custo[1]

# # Teste:
# matriz_custos = [
#     [INF, 10,  15,  20],
#     [10,  INF, 35,  25],
#     [15,  35,  INF, 30],
#     [20,  25,  30,  INF]
# ]
# # Solução ótima: 80 (0 -> 1 -> 3 -> 2 -> 0)

# custo, caminho = resolver_tsp_levitin_bb(matriz_custos)
# print(f"Custo: {custo}, Caminho: {caminho}")