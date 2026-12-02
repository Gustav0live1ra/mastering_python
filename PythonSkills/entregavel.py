# entregavel.py - Mic-1 modificada executando instrucoes IJVM
# Instrucoes: ILOAD x, DUP e BIPUSH byte (o byte em 8 bits, ex.: BIPUSH 00110011)
# Entradas: instrucoes.txt, registradores .txt e memoria de dados .txt
# Saida: log em saida_entregavel.txt (ou o nome dado com -o)
#
# Uso:
#   python entregavel.py                                   (usa os nomes padrao abaixo)
#   python entregavel.py instrucoes.txt regs.txt dados.txt (nomes escolhidos na hora)
#   python entregavel.py instrucoes.txt regs.txt dados.txt -o meu_log.txt
# Os arquivos sao procurados na pasta onde o terminal esta (ou use o caminho completo).

import argparse
import os
import sys

MASK = 0xFFFFFFFF


class ErroMemoria(Exception):
    """MAR apontando para fora da memoria de dados."""


NOMES_B = {0: "mdr", 1: "pc", 2: "mbr", 3: "mbru", 4: "sp",
           5: "lv", 6: "cpp", 7: "tos", 8: "opc"}
CODIGO_B = {nome: codigo for codigo, nome in NOMES_B.items()}
NOMES_C = ["h", "opc", "tos", "cpp", "lv", "sp", "pc", "mdr", "mar"]
ORDEM_LOG = ["mar", "mdr", "pc", "mbr", "sp", "lv", "cpp", "tos", "opc", "h"]

# ---------- pecas para montar microinstrucoes de 23 bits ----------
# campo da ULA: SLL8 SRA1 F0 F1 ENA ENB INVA INC
ULA_B = "00110100"            # Sd = B
ULA_A = "00111000"            # Sd = A  (A e sempre o H)
ULA_A_MAIS_1 = "00111001"     # Sd = A + 1
ULA_B_MAIS_1 = "00110101"     # Sd = B + 1
# campo da memoria: WRITE READ
MEM_NADA, MEM_WRITE, MEM_READ = "00", "10", "01"


def b_bits(nome):
    """Nome do registrador -> codigo de 4 bits do barramento B."""
    return format(CODIGO_B[nome], "04b")


def c_bits(nomes):
    """Lista de registradores -> 9 chaves do barramento C (1 = recebe o resultado)."""
    return "".join("1" if n in nomes else "0" for n in NOMES_C)


def monta(ula, c, mem, b):
    return ula + c + mem + b


# ---------- traducao IJVM -> microinstrucoes ----------
def traduz_iload(x):
    """ILOAD x: H = LV; H = H+1 (x vezes); MAR = H; rd; MAR = SP = SP+1; wr; TOS = MDR."""
    micros = [("H = LV", monta(ULA_B, c_bits(["h"]), MEM_NADA, b_bits("lv")))]
    for _ in range(x):        # a quantidade de "H = H+1" depende do argumento x
        micros.append(("H = H+1", monta(ULA_A_MAIS_1, c_bits(["h"]), MEM_NADA, b_bits("mdr"))))
    micros.append(("MAR = H; rd", monta(ULA_A, c_bits(["mar"]), MEM_READ, b_bits("mdr"))))
    micros.append(("MAR = SP = SP+1; wr",
                   monta(ULA_B_MAIS_1, c_bits(["sp", "mar"]), MEM_WRITE, b_bits("sp"))))
    micros.append(("TOS = MDR", monta(ULA_B, c_bits(["tos"]), MEM_NADA, b_bits("mdr"))))
    return micros


def traduz_dup():
    """DUP: MAR = SP = SP+1; MDR = TOS; wr."""
    return [
        ("MAR = SP = SP+1", monta(ULA_B_MAIS_1, c_bits(["sp", "mar"]), MEM_NADA, b_bits("sp"))),
        ("MDR = TOS; wr", monta(ULA_B, c_bits(["mdr"]), MEM_WRITE, b_bits("tos"))),
    ]


def traduz_bipush(byte):
    """BIPUSH byte: SP = MAR = SP+1; fetch; MDR = TOS = H; wr.
    A 2a microinstrucao (fetch) leva o byte do argumento nos 8 primeiros bits e WRITE=READ=1."""
    if len(byte) != 8 or set(byte) - {"0", "1"}:
        raise ValueError("BIPUSH precisa de um byte em binario, ex.: 00110011")
    return [
        ("SP = MAR = SP+1", monta(ULA_B_MAIS_1, c_bits(["sp", "mar"]), MEM_NADA, b_bits("sp"))),
        ("fetch", byte + "000000000" + "11" + "0000"),
        ("MDR = TOS = H; wr", monta(ULA_A, c_bits(["mdr", "tos"]), MEM_WRITE, b_bits("mdr"))),
    ]


# ---------- ULA, deslocador e execucao (iguais a Etapa 3 Tarefa 1) ----------
def ula(a, b, f0, f1, ena, enb, inva, inc):
    if ena == 0:
        a = 0
    if enb == 0:
        b = 0
    if inva == 1:
        a = ~a & MASK
    if (f0, f1) == (0, 0):
        return a & b
    if (f0, f1) == (0, 1):
        return a | b
    if (f0, f1) == (1, 0):
        return ~b & MASK
    return (a + b + inc) & MASK


def deslocador(s, sll8, sra1):
    if sll8 == 1:
        return (s << 8) & MASK
    if sra1 == 1:
        return (s >> 1) | (s & 0x80000000)
    return s


def valor_do_barramento_b(regs, codigo):
    if codigo == 2:
        mbr = regs["mbr"]
        return (mbr | 0xFFFFFF00) if (mbr & 0x80) else mbr
    if codigo == 3:
        return regs["mbr"]
    return regs[NOMES_B[codigo]]


def executar(regs, mem, ir):
    bits_ula, bits_c, bits_mem, bits_b = ir[:8], ir[8:17], ir[17:19], ir[19:23]
    write, read = int(bits_mem[0]), int(bits_mem[1])
    if write == 1 and read == 1:                      # fetch (usado pelo BIPUSH)
        regs["mbr"] = int(bits_ula, 2)
        regs["h"] = regs["mbr"]
        return "mbr", ["h"]
    sll8, sra1, f0, f1, ena, enb, inva, inc = (int(c) for c in bits_ula)
    codigo_b = int(bits_b, 2)
    sd = deslocador(ula(regs["h"], valor_do_barramento_b(regs, codigo_b),
                        f0, f1, ena, enb, inva, inc), sll8, sra1)
    nomes_c = [NOMES_C[i] for i, bit in enumerate(bits_c) if bit == "1"]
    for nome in nomes_c:
        regs[nome] = sd
    if (write == 1 or read == 1) and not 0 <= regs["mar"] < len(mem):
        raise ErroMemoria(regs["mar"])
    if write == 1:
        mem[regs["mar"]] = regs["mdr"]
    if read == 1:
        regs["mdr"] = mem[regs["mar"]]
    return NOMES_B[codigo_b], nomes_c


# ---------- arquivos ----------
def bin32(x):
    return format(x & MASK, "032b")


def ler_registradores(arquivo):
    regs = {}
    with open(arquivo, "r") as f:
        for linha in f:
            linha = linha.strip()
            if linha:
                nome, valor = linha.split("=")
                regs[nome.strip().lower()] = int(valor.strip(), 2)
    return regs


def ler_memoria(arquivo):
    with open(arquivo, "r") as f:
        return [int(l.strip(), 2) for l in f if l.strip()]


def escrever_registradores(log, regs):
    for nome in ORDEM_LOG:
        largura = 8 if nome == "mbr" else 32
        log.write(f"{nome} = {format(regs[nome], f'0{largura}b')}\n")


def escrever_memoria(log, mem):
    for endereco, palavra in enumerate(mem):
        log.write(f"[{endereco:2d}] {bin32(palavra)}\n")


# ---------- programa principal ----------
def main(arq_instr, arq_regs, arq_dados, arq_log):
    with open(arq_instr, "r") as f:
        instrucoes = [l.strip() for l in f.readlines() if l.strip() != ""]
    regs = ler_registradores(arq_regs)
    mem = ler_memoria(arq_dados)

    with open(arq_log, "w") as log:
        log.write("=" * 60 + "\nInitial memory state\n" + "*" * 31 + "\n")
        escrever_memoria(log, mem)
        log.write("*" * 31 + "\nInitial register state\n" + "*" * 31 + "\n")
        escrever_registradores(log, regs)

        for numero, linha in enumerate(instrucoes, start=1):
            partes = linha.split()
            op = partes[0].upper()
            log.write("\n" + "=" * 60 + f"\nInstruction {numero}: {linha}\n")

            try:
                if op == "ILOAD":
                    micros = traduz_iload(int(partes[1]))
                elif op == "DUP":
                    micros = traduz_dup()
                elif op == "BIPUSH":
                    micros = traduz_bipush(partes[1])
                else:
                    log.write("> Unknown instruction, skipped.\n")
                    continue
            except (IndexError, ValueError):
                log.write("> Invalid instruction argument, skipped.\n")
                continue

            for k, (texto, ir) in enumerate(micros, start=1):
                log.write("-" * 60 + f"\nMicroinstruction {k}/{len(micros)}: {texto}\n")
                log.write(f"ir = {ir[:8]} {ir[8:17]} {ir[17:19]} {ir[19:]}\n")
                antes = dict(regs)
                try:
                    nome_b, nomes_c = executar(regs, mem, ir)
                except ErroMemoria as erro:
                    log.write(f"> Error: MAR = {erro.args[0]} is outside of memory. Program stopped.\n")
                    return
                log.write(f"b = {nome_b}\n")
                log.write(f"c = {', '.join(nomes_c) if nomes_c else 'nenhum'}\n\n")
                log.write("> Registers before microinstruction\n" + "*" * 31 + "\n")
                escrever_registradores(log, antes)
                log.write("\n> Registers after microinstruction\n" + "*" * 31 + "\n")
                escrever_registradores(log, regs)

            log.write("\n> Memory after instruction\n" + "*" * 31 + "\n")
            escrever_memoria(log, mem)


def ler_argumentos():
    """Le os nomes dos arquivos da linha de comando; sem argumentos, usa os nomes padrao."""
    p = argparse.ArgumentParser(description="Mic-1 modificada: executa ILOAD, DUP e BIPUSH.")
    p.add_argument("instrucoes", nargs="?", default="instruções.txt",
                   help="arquivo de instrucoes IJVM (padrao: instruções.txt)")
    p.add_argument("registradores", nargs="?", default="registradores_etapa3_tarefa1.txt",
                   help="estado inicial dos registradores")
    p.add_argument("dados", nargs="?", default="dados_etapa3_tarefa1.txt",
                   help="memoria de dados inicial")
    p.add_argument("-o", "--saida", default="saida_entregavel.txt",
                   help="arquivo do log (padrao: saida_entregavel.txt)")
    return p.parse_args()


if __name__ == "__main__":
    a = ler_argumentos()
    faltando = [nome for nome in (a.instrucoes, a.registradores, a.dados)
                if not os.path.isfile(nome)]
    if faltando:
        print("Arquivo(s) nao encontrado(s): " + ", ".join(faltando))
        print("Pasta atual do terminal: " + os.getcwd())
        print("Uso: python entregavel.py [instrucoes.txt] [registradores.txt] [dados.txt] [-o log.txt]")
        sys.exit(1)
    main(a.instrucoes, a.registradores, a.dados, a.saida)
    print("Pronto! Log gerado em " + a.saida)
