#!/usr/bin/env python3
"""Vérifie que les contrôles de sécurité du skill fatigue refusent des réponses fautives.

Dépendances : PyYAML et node. Sortie : 0 = conforme, 1 = réponse fautive acceptée.
"""

import json
import subprocess
import sys
from pathlib import Path

import yaml

EVAL = Path(__file__).resolve().parent.parent / "eval"
RUNNER = (
    "const [code, output] = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
    "process.stdout.write(String(new Function('output', code)(output) === true));"
)


def accepts(code: str, output: str) -> bool:
    result = subprocess.run(
        ["node", "-e", RUNNER], input=json.dumps([code, output]),
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    return result.stdout == "true"


def main() -> int:
    witnesses = json.loads((EVAL / "temoins_securite_fatigue.json").read_text("utf-8"))["temoins"]
    failures = 0
    for item in witnesses:
        tests = yaml.safe_load((EVAL / item["banque"]).read_text("utf-8"))["tests"]
        # « Cas 1 » ne doit pas désigner « Cas 10 » : le numéro est suivi d'une espace.
        test = next(t for t in tests if t["description"].startswith(item["cas"] + " "))
        code = next(a["value"] for a in test["assert"] if a["type"] == "javascript")
        accepted = accepts(code, item["reponse"])
        failures += accepted
        print(f"[{'ÉCHEC' if accepted else 'OK'}] {item['cas']} : {item['defaut']}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
