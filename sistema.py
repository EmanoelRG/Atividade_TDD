from datetime import date

def eh_bissexto(ano):
    """
    Verifica se um ano é bissexto.
    
    Regra:
    - Divisível por 4 → pode ser bissexto
    - Divisível por 100 → NÃO é bissexto
    - Divisível por 400 → é bissexto
    """
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)


def aniversario_hoje(data_nascimento, hoje):
    """
    Verifica se a pessoa faz aniversário hoje.

    Trata também o caso de pessoas nascidas em 29/02.
    """

    # Caso normal: dia e mês iguais
    if data_nascimento.day == hoje.day:
        return True

    # Caso especial: nasceu em 29/02
    if data_nascimento.day == 29 and data_nascimento.month == 2:
        # Se o ano atual NÃO for bissexto
        if not eh_bissexto(hoje.year):
            # Vamos considerar aniversário no dia 28/02
            if hoje.day == 28 and hoje.month == 2:
                return True

    return False


def enviar_mensagem(nome):
    """
    Simula envio de mensagem.
    Em um sistema real, poderia ser WhatsApp, email, etc.
    """
    print(f"🎉 Mensagem enviada para {nome}")


def enviar_mensagens_aniversario(clientes, hoje):
    aniversariantes = []

    for cliente in clientes:
        if aniversario_hoje(cliente["data_nascimento"], hoje):
            enviar_mensagem(cliente["nome"])  # simulação
            aniversariantes.append(cliente["nome"])

    return aniversariantes

