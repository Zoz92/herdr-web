"""La sandbox où tourne le programme d'un terminal hc. Une seule règle, lue par le tableau des agents (la page) et par
tools/agents_info.py (le mod agents-panel de herdr-app), pour que les deux disent la même chose."""
from pathlib import Path

BACS = {"sas": "microsandbox", "msb": "microsandbox", "sbx": "docker", "microvm-run": "microvm"}


def bac(term) -> str | None:
    """La sandbox d'un terminal hc, ou None. Seul le NOM DU PROGRAMME compte (argv 0, ou 1 derrière un interpréteur) :
    un « sas » dans une consigne ou un chemin ne fait pas une sandbox. L'étiquette hc `bac` le dit quand l'argv ne le
    dit pas (ssh vers une microVM)."""
    labels, argv = term.get("labels"), term.get("argv")
    e = labels.get("bac") if isinstance(labels, dict) else None
    if e in BACS.values():
        return e
    argv = [str(x) for x in argv] if isinstance(argv, list) else []
    noms = [Path(x).name for x in argv[:2]]
    if noms and noms[0] in BACS:
        return BACS[noms[0]]
    if len(noms) == 2 and (noms[0].startswith("python") or noms[0] in ("bash", "sh", "env")) and noms[1] in BACS:
        return BACS[noms[1]]
    return None
