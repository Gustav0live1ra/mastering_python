"""
Projeto 1 - Linguagens Formais e Computabilidade
Minimização de AFDs (algoritmo de Moore / refinamento de partições)

Formato do AFD (dicionário Python ou arquivo JSON). As transições seguem o
formato mostrado no enunciado (estado -> símbolo -> destino); foram
acrescentados os campos "alfabeto", "inicial" e "finais":

{
  "alfabeto": ["a", "b"],
  "inicial": "q0",
  "finais": ["q1"],
  "transicoes": {
    "q0": {"a": "q1", "b": "q0"},
    "q1": {"a": "q0", "b": "q1"}
  }
}

Uso:
    python minimizador_afd.py                 -> roda os exemplos embutidos
    python minimizador_afd.py meu_afd.json    -> minimiza um AFD do arquivo
"""

import json
import sys
from itertools import product

POCO = "poço"  # nome do estado-poço, criado só se o AFD for parcial


# ----------------------------------------------------------------------
# Utilidades básicas
# ----------------------------------------------------------------------

def todos_estados(afd):
    """Conjunto de todos os estados mencionados no AFD."""
    estados = set(afd["transicoes"].keys())
    estados.add(afd["inicial"])
    estados.update(afd["finais"])
    for destinos in afd["transicoes"].values():
        estados.update(destinos.values())
    return estados


def aceita(afd, cadeia):
    """Simula o AFD sobre a cadeia. Transição ausente => rejeita."""
    estado = afd["inicial"]
    for simbolo in cadeia:
        estado = afd["transicoes"].get(estado, {}).get(simbolo)
        if estado is None:
            return False
    return estado in afd["finais"]


def imprimir_afd(afd, titulo):
    """Mostra o AFD como tabela. '->' marca o inicial e '*' os finais."""
    alfabeto = afd["alfabeto"]
    estados = sorted(todos_estados(afd))
    print(f"\n{titulo}  ({len(estados)} estados)")
    largura = max(max(len(s) for s in estados) + 4, 10)
    cabecalho = " " * 5 + "estado".ljust(largura) + "".join(
        f"{a:<{largura}}" for a in alfabeto)
    print(cabecalho)
    for s in estados:
        marca = ("->" if s == afd["inicial"] else "  ") + \
                ("*" if s in afd["finais"] else " ")
        linha = f"{marca:<5}" + s.ljust(largura)
        for a in alfabeto:
            destino = afd["transicoes"].get(s, {}).get(a, "-")
            linha += destino.ljust(largura)
        print(linha)


# ----------------------------------------------------------------------
# Passo 0: preparar o AFD (remover inalcançáveis e completar)
# ----------------------------------------------------------------------

def remover_inalcancaveis(afd):
    """Busca em profundidade a partir do inicial; descarta o que não for visitado."""
    visitados = {afd["inicial"]}
    pilha = [afd["inicial"]]
    while pilha:
        estado = pilha.pop()
        for destino in afd["transicoes"].get(estado, {}).values():
            if destino not in visitados:
                visitados.add(destino)
                pilha.append(destino)

    return {
        "alfabeto": afd["alfabeto"],
        "inicial": afd["inicial"],
        "finais": [s for s in afd["finais"] if s in visitados],
        "transicoes": {
            s: dict(afd["transicoes"].get(s, {})) for s in visitados
        },
    }


def completar(afd):
    """Se faltar alguma transição, cria um estado-poço que absorve tudo."""
    alfabeto = afd["alfabeto"]
    transicoes = {s: dict(t) for s, t in afd["transicoes"].items()}
    faltando = any(a not in transicoes[s] for s in transicoes for a in alfabeto)

    if faltando:
        transicoes[POCO] = {a: POCO for a in alfabeto}
        for s in transicoes:
            for a in alfabeto:
                transicoes[s].setdefault(a, POCO)

    return {
        "alfabeto": alfabeto,
        "inicial": afd["inicial"],
        "finais": list(afd["finais"]),
        "transicoes": transicoes,
    }, faltando


# ----------------------------------------------------------------------
# Algoritmo de Moore (refinamento de partições)
# ----------------------------------------------------------------------

def minimizar(afd, verbose=True):
    """Devolve o AFD mínimo equivalente ao AFD recebido."""
    log = print if verbose else (lambda *args, **kwargs: None)
    alfabeto = afd["alfabeto"]

    # Passo 0: limpar o AFD
    antes = len(todos_estados(afd))
    afd = remover_inalcancaveis(afd)
    removidos = antes - len(todos_estados(afd))
    log(f"\n[Passo 0] Estados inalcançáveis removidos: {removidos}")
    afd, criou_poco = completar(afd)
    if criou_poco:
        log(f"[Passo 0] AFD era parcial: criado o estado '{POCO}'")

    trans = afd["transicoes"]
    finais = set(afd["finais"])
    estados = sorted(trans.keys())

    # Passo 1: partição inicial -> grupo 1 = finais, grupo 0 = não finais
    grupo = {s: (1 if s in finais else 0) for s in estados}
    log("\n[Passo 1] Partição inicial (finais x não finais):")
    for g in sorted(set(grupo.values())):
        log(f"   grupo {g}: {[s for s in estados if grupo[s] == g]}")

    # Passo 2: refinar até estabilizar
    rodada = 0
    while True:
        rodada += 1

        # assinatura = (meu grupo, grupo do destino para cada símbolo)
        assinatura = {
            s: (grupo[s],) + tuple(grupo[trans[s][a]] for a in alfabeto)
            for s in estados
        }

        # estados com a mesma assinatura ficam no mesmo grupo novo
        ids = {}
        for s in estados:
            ids.setdefault(assinatura[s], len(ids))
        novo_grupo = {s: ids[assinatura[s]] for s in estados}

        grupos_antes = len(set(grupo.values()))
        grupos_depois = len(ids)

        log(f"\n[Passo 2 - rodada {rodada}] assinatura = (grupo, "
            + ", ".join(f"grupo após '{a}'" for a in alfabeto) + ")")
        for s in estados:
            log(f"   {s:<10} {assinatura[s]}  -> novo grupo {novo_grupo[s]}")
        log(f"   grupos: {grupos_antes} -> {grupos_depois}")

        grupo = novo_grupo
        if grupos_depois == grupos_antes:  # nada se separou: estabilizou
            log("   Nenhum grupo se separou: partição estável.")
            break

    # Passo 3: montar o AFD mínimo (cada grupo vira um estado)
    membros = {}
    for s in estados:
        membros.setdefault(grupo[s], []).append(s)
    nome = {g: "{" + ",".join(m) + "}" for g, m in membros.items()}

    minimo = {
        "alfabeto": alfabeto,
        "inicial": nome[grupo[afd["inicial"]]],
        "finais": sorted(nome[g] for g, m in membros.items()
                         if m[0] in finais),
        "transicoes": {},
    }
    for g, m in membros.items():
        representante = m[0]  # qualquer membro serve: são equivalentes
        minimo["transicoes"][nome[g]] = {
            a: nome[grupo[trans[representante][a]]] for a in alfabeto
        }
    return minimo


# ----------------------------------------------------------------------
# Testes
# ----------------------------------------------------------------------

def equivalentes(afd1, afd2, tamanho_max=8):
    """Compara os dois AFDs em TODAS as cadeias até 'tamanho_max'.
    Devolve (True, None) ou (False, cadeia_que_diverge)."""
    alfabeto = afd1["alfabeto"]
    for n in range(tamanho_max + 1):
        for tupla in product(alfabeto, repeat=n):
            cadeia = "".join(tupla)
            if aceita(afd1, cadeia) != aceita(afd2, cadeia):
                return False, cadeia
    return True, None


def mostrar_cadeias(original, minimo, cadeias):
    """Imprime o veredito dos dois AFDs para cada cadeia de teste."""
    print("\nTeste com cadeias (antes x depois da minimização):")
    print(f"   {'cadeia':<12}{'original':<12}{'mínimo':<12}")
    for c in cadeias:
        r1 = "aceita" if aceita(original, c) else "rejeita"
        r2 = "aceita" if aceita(minimo, c) else "rejeita"
        texto = c if c else "ε (vazia)"
        print(f"   {texto:<12}{r1:<12}{r2:<12}")


def executar(nome, afd, cadeias):
    print("=" * 70)
    print(f"EXEMPLO: {nome}")
    print("=" * 70)

    imprimir_afd(afd, "AFD ORIGINAL")
    minimo = minimizar(afd)
    imprimir_afd(minimo, "AFD MINIMIZADO")

    n_orig = len(todos_estados(afd))
    n_min = len(todos_estados(minimo))
    print(f"\nEstados: {n_orig} -> {n_min}")
    if n_min > n_orig:
        print("(obs.: o AFD original era parcial; o mínimo é completo, "
              "então inclui o estado-poço)")

    mostrar_cadeias(afd, minimo, cadeias)

    ok, contra = equivalentes(afd, minimo)
    if ok:
        print("\n[TESTE] Equivalência (todas as cadeias até tamanho 8): OK")
    else:
        print(f"\n[TESTE] FALHOU na cadeia {contra!r}")

    de_novo = minimizar(minimo, verbose=False)
    ok2 = len(todos_estados(de_novo)) == n_min
    print(f"[TESTE] Idempotência (minimizar o mínimo não muda nada): "
          f"{'OK' if ok2 else 'FALHOU'}")
    print()


# ----------------------------------------------------------------------
# Exemplos embutidos
# ----------------------------------------------------------------------

EXEMPLOS = {
    # Termina em "ab", escrito com 5 estados (o mínimo tem 3)
    "termina em 'ab' (5 estados, 2 redundantes)": (
        {
            "alfabeto": ["a", "b"],
            "inicial": "q0",
            "finais": ["q2"],
            "transicoes": {
                "q0": {"a": "q1", "b": "q3"},
                "q1": {"a": "q4", "b": "q2"},
                "q2": {"a": "q1", "b": "q3"},
                "q3": {"a": "q4", "b": "q0"},
                "q4": {"a": "q1", "b": "q2"},
            },
        },
        ["", "ab", "aab", "aba", "bbab", "abab", "bbb"],
    ),
    # Número par de 'a's, com 4 estados (o mínimo tem 2)
    "número par de 'a's (4 estados, 2 redundantes)": (
        {
            "alfabeto": ["a", "b"],
            "inicial": "q0",
            "finais": ["q0", "q2"],
            "transicoes": {
                "q0": {"a": "q1", "b": "q0"},
                "q1": {"a": "q2", "b": "q1"},
                "q2": {"a": "q3", "b": "q2"},
                "q3": {"a": "q0", "b": "q3"},
            },
        },
        ["", "a", "aa", "aab", "baba", "bbb", "aaa"],
    ),
    # Tem estados inalcançáveis (q5 e q6 nunca são visitados)
    "com estados inalcançáveis": (
        {
            "alfabeto": ["a", "b"],
            "inicial": "q0",
            "finais": ["q1"],
            "transicoes": {
                "q0": {"a": "q1", "b": "q0"},
                "q1": {"a": "q0", "b": "q1"},
                "q5": {"a": "q6", "b": "q0"},
                "q6": {"a": "q5", "b": "q1"},
            },
        },
        ["", "a", "b", "ab", "aab", "ba"],
    ),
    # AFD parcial: faltam transições, então o algoritmo cria o poço
    "AFD parcial (faltam transições)": (
        {
            "alfabeto": ["a", "b"],
            "inicial": "q0",
            "finais": ["q2"],
            "transicoes": {
                "q0": {"a": "q1"},
                "q1": {"b": "q2"},
                "q2": {},
            },
        },
        ["", "a", "ab", "aba", "b", "abb"],
    ),
    # Já é mínimo: nada deve mudar
    "já é mínimo (termina em 'ab', 3 estados)": (
        {
            "alfabeto": ["a", "b"],
            "inicial": "A",
            "finais": ["C"],
            "transicoes": {
                "A": {"a": "B", "b": "A"},
                "B": {"a": "B", "b": "C"},
                "C": {"a": "B", "b": "A"},
            },
        },
        ["", "ab", "aab", "aba", "bab"],
    ),
}


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            afd = json.load(f)
        cadeias = sys.argv[2:] or ["", "a", "b", "ab", "ba", "aab", "abab"]
        executar(sys.argv[1], afd, cadeias)
    else:
        for nome, (afd, cadeias) in EXEMPLOS.items():
            executar(nome, afd, cadeias)


if __name__ == "__main__":
    main()
