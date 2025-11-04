def agendamento_eventos(eventos):
    # 1. Ordena os eventos pelo horário de término
    # A complexidade deste passo é O(n log n)
    try:
        eventos.sort(key=lambda evento: evento[1])
    except (TypeError, IndexError):
        # Fallback se a estrutura não for [inicio, fim]
        # (Em um cenário real, trataria melhor essa exceção)

        print("Erro: formato de evento inválido. Esperando (inicio, fim).")
        return []
    if not eventos:
        return []
    selecionados = []
    # 3. Adiciona o primeiro evento (o que termina mais cedo)
    selecionados.append(eventos[0])
    # 4. Guarda o horário de término do último evento selecionado
    ultimo_termino = eventos[0][1]
    # 5. Percorre o restante dos eventos
    # A complexidade deste loop é O(n)

    for i in range(1, len(eventos)):
        evento_atual = eventos[i]
        inicio_atual = evento_atual[0]
        # 6. Se o evento atual começar depois (ou no mesmo tempo) que
        # o último selecionado terminou, ele é compatível.
        if inicio_atual >= ultimo_termino:
            # 7. Adiciona à lista
            selecionados.append(evento_atual)
            # 8. Atualiza o último horário de término

            ultimo_termino = evento_atual[1]
    # 9. Retorna a lista de eventos compatíveis

    return selecionados
# # Exemplo de Teste:
# # (início, fim)
# eventos_lista = [
#     (1, 4),  # A
#     (3, 5),  # B
#     (0, 6),  # C
#     (5, 7),  # D
#     (3, 8),  # E
#     (5, 9),  # F
#     (6, 10), # G
#     (8, 11), # H
#     (8, 12), # I
#     (2, 13), # J
#     (12, 14) # K
# ]

# # Esperado (ordenado por término): (1, 4), (5, 7), (8, 11), (12, 14)
# # Ou (1, 4), (5, 7), (8, 12) [depende da implementação da ordenação estável]
# # Ou (1, 4), (5, 9), (12, 14) [depende da ordenação]
# resultado = agendamento_eventos(eventos_lista)
# print(f"Total de eventos selecionados: {len(resultado)}")
# print(f"Eventos: {resultado}")