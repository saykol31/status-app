#!/usr/bin/env python3
# Pieza 4b-2 (lado app): la flota de la casa en el modal de flotas.
#
# El modal de flotas de Status trae la lista escrita a mano con las
# cuatro flotas del fabricante; la de la casa no puede aparecer
# aunque status-go la tenga registrada por el entorno. Este parche
# agrega la constante casa_penabarro y la suma a la lista del modal.
# El cambio de flota en si lo hace la propia app a su manera segura:
# guarda el nombre en sus ajustes y lo aplica al volver a entrar
# (sin SwitchFleet, sin tocar la configuracion guardada).
#
# Uso: copiar a la RAIZ del fork status-app y correr:
#   python3 parche_app_4b2.py

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent

PARES = [
    ("ui/imports/utils/Constants.qml",
     '    readonly property string status_staging: "status.staging"\n',
     '    readonly property string status_staging: "status.staging"\n'
     '    readonly property string casa_penabarro: "casa.penabarro"\n'),
    ("ui/app/AppLayouts/Profile/popups/FleetsModal.qml",
     '            model: [Constants.waku_sandbox, Constants.waku_test, Constants.status_prod,\n'
     '                Constants.status_staging]\n',
     '            model: [Constants.waku_sandbox, Constants.waku_test, Constants.status_prod,\n'
     '                Constants.status_staging, Constants.casa_penabarro]\n'),
]


def main() -> int:
    errores = []
    por_archivo = {}
    for ruta_rel, viejo, nuevo in PARES:
        por_archivo.setdefault(ruta_rel, []).append((viejo, nuevo))
    for ruta_rel, pares in por_archivo.items():
        ruta = RAIZ / ruta_rel
        texto = ruta.read_bytes().decode("utf-8")
        crlf = "\r\n" in texto
        fallo = None
        for viejo, nuevo in pares:
            v, n = (viejo.replace("\n", "\r\n"), nuevo.replace("\n", "\r\n")) if crlf else (viejo, nuevo)
            cuenta = texto.count(v)
            if cuenta != 1:
                fallo = f"{ruta_rel}: un texto viejo aparece {cuenta} veces (quiero 1)"
                break
            texto = texto.replace(v, n)
        if fallo:
            errores.append(fallo)
            continue
        ruta.write_bytes(texto.encode("utf-8"))
        print(f"OK  {ruta_rel} ({len(pares)} pares)")
    if errores:
        print("\nERRORES:")
        for e in errores:
            print(" -", e)
        return 1
    print("\nParche aplicado sin errores.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
