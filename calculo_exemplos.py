"""Frente 3 - verificacao dos exemplos (dados SIMULADOS), alinhada ao modelo de dados da Frente 2.

Le registros no formato da Frente 2 (dicionario por ID) e aplica as regras de
diagnostico, risco e priorizacao da Frente 3. Nao e o sistema do CMA: serve para
conferir que os numeros do README estao certos. Saida: tabela + exemplos.json
"""
import json
from datetime import datetime, timedelta, timezone
import numpy as np

BRT = timezone(timedelta(hours=-3))
AGORA = datetime(2026, 11, 30, 12, 0, tzinfo=BRT)

# ---- parametros (propostas iniciais, ajustaveis com dados reais) ----
LIMITE_COMUNICACAO_H = 24      # sem comunicacao ha mais que isso -> "sem diagnostico atualizado"
TEND_ACENTUADA = -1.0          # pontos percentuais de disponibilidade por dia
LIMIAR_DISP = 80.0             # disponibilidade (%) usada como alvo da previsao
R2_MIN, N_MIN = 0.70, 7        # criterios para confiar na tendencia/previsao
IMPACTO = {"baixa": 2, "media": 3, "alta": 4, "muito alta": 5}   # criticidade -> I
FAIXAS = [(15, "ALTA", "alta", "Priorizar atendimento"),
          (8, "MEDIA", "média", "Programar manutenção"),
          (5, "BAIXA", "baixa", "Inspecionar")]
SEM = ("SEM", "sem intervenção imediata", "Monitorar")

# ---- registros simulados no formato da Frente 2 ----
from pathlib import Path
BASE = Path(__file__).resolve().parent
with (BASE / "exemplos_formato_frente2.json").open(encoding="utf-8") as arquivo:
    EQ = json.load(arquivo)
for registro in EQ.values():
    registro["disp"] = registro["disponibilidade_diaria_pct"]


def regressao(y):
    """Minimos quadrados y = a + b*x (x = 1..n). Devolve a, b, R2."""
    x = np.arange(1, len(y) + 1, dtype=float); y = np.asarray(y, dtype=float)
    b = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    a = y.mean() - b * x.mean()
    ss_res = ((y - (a + b * x)) ** 2).sum(); ss_tot = ((y - y.mean()) ** 2).sum()
    return a, b, (1 - ss_res / ss_tot if ss_tot else 1.0)


def horas_sem_comunicar(r):
    return (AGORA - datetime.fromisoformat(r["ultima_comunicacao"])).total_seconds() / 3600


def diagnosticar(r, tendencia_ok, b):
    """Devolve (condicao, probabilidade P, motivos)."""
    motivos = []
    if horas_sem_comunicar(r) > LIMITE_COMUNICACAO_H or r["status_operacional"] == "desconhecido":
        return "SEM", 3, [f"sem comunicação há {horas_sem_comunicar(r)/24:.0f} dias (limite {LIMITE_COMUNICACAO_H} h): não pode ser considerado normal"]
    grave = any(o["severidade"] == "alta" for o in r["ocorrencias_abertas"])
    if r["status_operacional"] == "indisponivel" or grave:
        return "CRITICO", 5, ["status indisponível" if r["status_operacional"] == "indisponivel" else "falha de severidade alta aberta"]
    vencida = datetime.fromisoformat(r["proxima_manutencao"]).date() < AGORA.date()
    degradado = r["status_operacional"] == "degradado" or bool(r["ocorrencias_abertas"])
    piora = tendencia_ok and b <= TEND_ACENTUADA
    if degradado: motivos.append("status degradado ou ocorrência aberta")
    if piora: motivos.append(f"tendência de queda da disponibilidade ({b:.2f} p.p./dia)")
    if vencida: motivos.append("manutenção preventiva vencida")
    if not motivos:
        return "NORMAL", 1, ["nenhuma regra de atenção ou crítico acionada"]
    p = 2 + (1 if degradado else 0) + (1 if piora else 0)
    return "ATENCAO", min(p, 5), motivos


def classe(R, cond):
    if cond == "NORMAL" or R < 5:
        return SEM[0], SEM[1], SEM[2]
    for lim, k, nome, acao in FAIXAS:
        if R >= lim:
            return k, nome, acao
    return SEM


def processar():
    out = []
    for id_, r in EQ.items():
        a = b = r2 = prev = None; tend_ok = False
        if r["disp"] and len(r["disp"]) >= N_MIN:
            a, b, r2 = regressao(r["disp"]); n = len(r["disp"])
            tend_ok = r2 >= R2_MIN
            if tend_ok and b < 0:
                ajust = a + b * n
                prev = 0.0 if ajust <= LIMIAR_DISP else (ajust - LIMIAR_DISP) / abs(b)
        cond, P, motivos = diagnosticar(r, tend_ok, b if b is not None else 0)
        I = IMPACTO[r["criticidade"]]; R = P * I
        k, nome, acao = classe(R, cond)
        if cond == "SEM": acao = "Inspecionar (verificar comunicação)"
        antiga = min((o["inicio"] for o in r["ocorrencias_abertas"]), default=None)
        out.append(dict(id=id_, tipo=r["tipo"], rodovia=r["localizacao"]["rodovia"], km=r["localizacao"]["km"],
                        sentido=r["localizacao"]["sentido"], criticidade=r["criticidade"], I=I,
                        status=r["status_operacional"], cond=cond, P=P, R=R, classe=k, nome=nome, acao=acao,
                        motivos=motivos, serie=r["disp"], a=a, b=b, r2=r2, prev_dias=prev,
                        n_ocorr=len(r["ocorrencias_abertas"]), ocorr_antiga=antiga,
                        ultima_com=r["ultima_comunicacao"], prox_manut=r["proxima_manutencao"]))
    return out


def fila(out):
    """Fila de manutencao: prioridade calculada (R), depois criticidade (I), depois ocorrencia mais antiga."""
    q = [d for d in out if d["classe"] != "SEM"]
    return sorted(q, key=lambda d: (-d["R"], -d["I"], d["ocorr_antiga"] or "9999"))


if __name__ == "__main__":
    out = processar()
    for d in out:
        print(d["id"], d["tipo"][:22].ljust(22), d["cond"].ljust(8), "P", d["P"], "I", d["I"], "R", d["R"], d["nome"], "|", d["acao"],
              "| b", None if d["b"] is None else round(d["b"], 2), "r2", None if d["r2"] is None else round(d["r2"], 3),
              "prev", None if d["prev_dias"] is None else round(d["prev_dias"], 1))
    print("FILA:", [d["id"] for d in fila(out)])
    d4 = next(d for d in out if d["id"] == "EQ004")
    x = np.arange(1, 11); pa, pb = np.polyfit(x, d4["serie"], 1)
    print("polyfit EQ004:", round(pb, 4), round(pa, 4), "| nosso:", round(d4["b"], 4), round(d4["a"], 4))
    # Verificação de coerência com o contrato e os exemplos documentados.
    classes = {"NORMAL": "normal", "ATENCAO": "atencao", "CRITICO": "critico", "SEM": "sem diagnostico atualizado"}
    prioridades = {"ALTA": "alta", "MEDIA": "media", "BAIXA": "baixa", "SEM": "sem intervenção imediata"}
    for d in out:
        assert classes[d["cond"]] == EQ[d["id"]]["classificacao"]
        assert prioridades[d["classe"]] == EQ[d["id"]]["prioridade_manutencao"]
    assert [d["id"] for d in fila(out)] == ["EQ003", "EQ004", "EQ002", "EQ005", "EQ006"]
    assert abs(d4["prev_dias"] - 6.9) < 0.1
    with (BASE / "exemplos.json").open("w", encoding="utf-8") as arquivo:
        json.dump(out, arquivo, ensure_ascii=False, indent=2)
    print("Validação dos seis exemplos e da fila: OK")
