import random

# Dicionario: cada chave e um atributo do personagem, o valor e o dado daquele atributo
rato = {
    'nome': 'Roxy',
    'vida': 100,
    'ataque': 22,  # reduzido para a luta ser mais justa
    'defesa': 6,
    'velocidade': 15
}

cobra = {
    'nome': 'Nordin',
    'vida': 100,
    'ataque': 28,  # cobra e mais forte no ataque
    'defesa': 10,  # cobra e mais resistente, dificultando os ataques do rato
    'velocidade': 7
}

print(f"{rato['nome']} - Vida: {rato['vida']} | Ataque: {rato['ataque']} | Defesa: {rato['defesa']}")
print(f"{cobra['nome']} - Vida: {cobra['vida']} | Ataque: {cobra['ataque']} | Defesa: {cobra['defesa']}")
print()

# Funcao precisa ser criada antes de ser chamada
def exibir_mochila(mochila):
    print("\nMochila:")
    for i, item in enumerate(mochila, 1):  # enumerate começa a contar do 1
        print(f"  {i}) {item}")

# Lista: guarda varios itens em ordem, pode adicionar e remover
mochila = ['queijo prado', 'pocao de cura']
mochila.append('garfo de cozinha')

# Tupla: como uma lista, mas imutavel - nao da para mudar depois de criada
# Usamos aqui porque a sequencia de ataques da cobra e fixa
ataques_cobra = ('mordida', 'choteio', 'veneno', 'mordis')

# Conjunto (set): guardara valores unicos, sem repeticao
# Ideal para status de batalha: nao adianta estar "envenenado" duas vezes
status_rato = set()

# Dicionario de golpes: vai mapear o nome do ataque com o dano que ele causa
# Os valores foram aumentados para a cobra ser uma ameaca real
golpes = {
    'mordida': 22,
    'arranhao': 16,
    'chicote': 26,
    'veneno': 10,
    'choteio': 20,
    'mordis': 24
}

# Dicionario onde o valor de cada chave e uma lista de acoes
historico = {
    'Rato': [],
    'Cobra': []
}

# turnos onde ocorrem as batalhas
turno = 1

while rato['vida'] > 0 and cobra['vida'] > 0:
    print(f"\n--- Turno {turno} ---")
    print(f"Roxy: {rato['vida']} HP  |  Nordin: {cobra['vida']} HP")

    # Turno do jogador: ele escolhe a acao
    acao = input("Acao (atacar / item / fugir): ").strip().lower()

    if acao == 'atacar':
        # random.randint gera um numero inteiro aleatorio entre os dois valores
        # isso cria variacao no dano: nao e sempre o mesmo numero
        dano_base = random.randint(rato['ataque'] - 4, rato['ataque'] + 4)
        dano = max(dano_base - cobra['defesa'], 1)

        # 20% de chance de acerto critico que dobra o dano
        critico = random.random() < 0.20  # random.random() retorna um float entre 0.0 e 1.0
        if critico:
            dano *= 2
            print(f"CRITICO! Roxy causou {dano} de dano em Nordin!")
        else:
            print(f"Roxy causou {dano} de dano em Nordin!")

        cobra['vida'] -= dano
        historico['Rato'].append(f"Turno {turno}: atacou ({dano} dano{'  CRITICO' if critico else ''})")

    elif acao == 'item':
        if mochila:  # so usa item se a mochila nao estiver vazia
            exibir_mochila(mochila)
            item_usado = mochila.pop(0)  # pop(0) remove e retorna o primeiro item
            rato['vida'] = min(rato['vida'] + 30, 100)  # cura 30, mas nao passa de 100
            print(f"Roxy usou '{item_usado}' e recuperou 30 de vida!")
            historico['Rato'].append(f"Turno {turno}: usou {item_usado}")
            status_rato.discard('envenenado')  # cura remove o veneno do conjunto
        else:
            print("Mochila vazia!")

    elif acao == 'fugir':
        print("Roxy fugiu! Fim de jogo.")
        break

    else:
        print("Acao invalida. Tente: atacar, item ou fugir")
        continue  # volta ao inicio do while sem avancar o turno

    # Turno da cobra: automatico, segue a sequencia da tupla
    if cobra['vida'] > 0:
        # % len() faz a sequencia reiniciar quando chega no ultimo ataque
        ataque = ataques_cobra[(turno - 1) % len(ataques_cobra)]

        # Cobra tambem tem variacao aleatoria no dano
        dano_base_cobra = random.randint(golpes.get(ataque, 10) - 3, golpes.get(ataque, 10) + 3)
        dano_cobra = max(dano_base_cobra - rato['defesa'], 1)

        # 15% de chance da cobra errar o ataque
        errou = random.random() < 0.15
        if errou:
            print(f"Nordin tentou '{ataque}' mas errou!")
            dano_cobra = 0
        else:
            rato['vida'] -= dano_cobra
            print(f"Nordin usou '{ataque}' e causou {dano_cobra} de dano!")

        historico['Cobra'].append(f"Turno {turno}: usou {ataque} ({dano_cobra} dano)")

        if ataque == 'veneno' and not errou:
            status_rato.add('envenenado')  # add no conjunto nao duplica se ja existir
            print("Roxy foi envenenada!")

    # Verifica se o status de veneno esta ativo e aplica dano extra
    if 'envenenado' in status_rato:
        rato['vida'] -= 8  # veneno mais forte: 8 por turno no lugar de 5
        print("Roxy sofre 8 de dano pelo veneno!")

    turno += 1

# Resultado de RatSnakes 
print("\n" + "=" * 40)
print("FIM DA BATALHA - EM RATSNAKES COMBATE")
print("=" * 40)

if rato['vida'] > 0:
    print(f"Vencedor: {rato['nome']}!")
elif cobra['vida'] > 0:
    print(f"Vencedor: {cobra['nome']}!")
else:
    print("Empate! Os dois cairam.")

print("\nHistorico da batalha:")
for nome, acoes in historico.items():
    print(f"{nome}:")
    for acao in acoes:
        print(f"  - {acao}")
