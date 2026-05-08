# HabitatPython — RatSnakes

Jogo de batalha em turnos feito em Python para aprender na prática os quatro tipos de coleção da linguagem: **Lista**, **Dicionário**, **Tupla** e **Conjunto**.

---

## Como jogar

```bash
python3 toca.py
```

Escolha seu personagem (Roxy o Rato ou Nordin a Cobra) e use os comandos:

- `atacar` — causa dano ao inimigo (com chance de crítico)
- `item` — usa o próximo item da mochila para curar 30 HP
- `fugir` — encerra a batalha

---

## O que aprendi — os 4 tipos de coleção

### Dicionário `{}`

Estrutura de chave e valor. Usado para guardar os atributos dos personagens.

```python
rato = {
    'nome': 'Roxy',
    'vida': 100,
    'ataque': 22,
    'defesa': 6
}

# Acessa um valor pela chave
print(rato['nome'])       # Roxy
print(rato.get('vida'))   # 100
```

No jogo: ficha do personagem, tabela de golpes e histórico de batalha.

---

### Lista `[]`

Coleção ordenada e mutável. Pode adicionar, remover e acessar por posição.

```python
mochila = ['queijo prado', 'pocao de cura']
mochila.append('garfo de cozinha')  # adiciona no final
item = mochila.pop(0)               # remove e retorna o primeiro
```

No jogo: mochila de itens de cada personagem, que vai esvaziando conforme são usados.

---

### Tupla `()`

Coleção ordenada e imutável. Depois de criada, não pode ser alterada.

```python
ataques_cobra = ('mordida', 'choteio', 'veneno', 'mordis')

# Acessa por posição, igual a lista
print(ataques_cobra[0])  # mordida

# Cicla pela sequencia usando %
ataque = ataques_cobra[(turno - 1) % len(ataques_cobra)]
```

No jogo: sequência fixa de ataques da IA — a cobra sempre ataca na mesma ordem porque esse comportamento não muda.

---

### Conjunto `set()`

Coleção sem ordem e sem valores repetidos. Ideal para status únicos.

```python
status = set()
status.add('envenenado')   # adiciona
status.add('envenenado')   # ignorado — ja existe
status.discard('envenenado')  # remove sem erro se nao existir

if 'envenenado' in status:
    vida -= 8
```

No jogo: status de efeito do personagem — não faz sentido estar "envenenado" duas vezes ao mesmo tempo.

---

## Resumo das diferenças

| Tipo       | Mutável | Ordenado | Chave própria | Repetição |
|------------|---------|----------|---------------|-----------|
| Lista      | Sim     | Sim      | Posição (0,1..)| Sim      |
| Dicionário | Sim     | Sim*     | Nome (string) | Não (chaves)|
| Tupla      | Não     | Sim      | Posição (0,1..)| Sim      |
| Conjunto   | Sim     | Não      | —             | Não       |

---

## Conceitos extras usados

- `random.randint(a, b)` — sorteia número inteiro entre a e b (variação de dano)
- `random.random() < 0.20` — retorna True 20% das vezes (chance de crítico)
- `enumerate(lista, 1)` — percorre a lista com índice começando em 1
- `max(valor, 1)` — garante dano mínimo de 1
- `min(vida + 30, 100)` — garante que a vida não passa de 100

---

## Tecnologias

- Python 3
- Biblioteca padrão: `random`

---

*Projeto de estudo — RatSnakes Battle*
