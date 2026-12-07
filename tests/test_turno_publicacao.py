from datetime import datetime
from zoneinfo import ZoneInfo

from tools import publicar_diario as P

BRT = ZoneInfo("America/Sao_Paulo")


def t(h, m=0, dia=7):
    return datetime(2026, 12, dia, h, m, tzinfo=BRT)


def test_salmo_atrasado_depois_da_meia_noite_e_o_de_ontem():
    assert P.dia_de_referencia("noite", t(2, 32)) == "2026-12-06"
    assert P.dia_de_referencia("noite", t(21, 0)) == "2026-12-07"
    assert P.dia_de_referencia("manha", t(6, 45)) == "2026-12-07"


def test_fim_da_producao_define_turno_pela_hora():
    assert P.periodo_pela_hora(t(23, 21)) == "noite"
    assert P.periodo_pela_hora(t(1, 0)) == "noite"
    assert P.periodo_pela_hora(t(6, 30)) == "manha"
    assert P.periodo_pela_hora(t(14, 48)) == "manha"
