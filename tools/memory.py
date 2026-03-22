"""
memory.py — Guardar y cargar contexto entre sesiones del consejo asesor.

Uso:
    python tools/memory.py save-session --proyecto "mi-saas" --veredictos '{"inversor": "...", "ventas": "..."}'
    python tools/memory.py load-sessions --limit 3
    python tools/memory.py update-project --id "proyecto-1" --campo clientes_pagando --valor 2
    python tools/memory.py show-projects
"""

import json
import argparse
from datetime import datetime
from pathlib import Path

MEMORY_DIR = Path(__file__).parent.parent / "memory"
PROJECTS_FILE = MEMORY_DIR / "projects.json"
SESSIONS_FILE = MEMORY_DIR / "sessions.json"


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def save_session(proyecto, veredictos, acciones=None):
    data = load_json(SESSIONS_FILE)
    session = {
        "id": data["total_sessions"] + 1,
        "fecha": datetime.now().isoformat(),
        "proyecto": proyecto,
        "veredictos": veredictos,
        "acciones": acciones or [],
    }
    data["sessions"].insert(0, session)
    data["total_sessions"] += 1
    save_json(SESSIONS_FILE, data)
    print(f"[OK] Sesion #{session['id']} guardada para proyecto: {proyecto}")


def load_sessions(limit=5):
    data = load_json(SESSIONS_FILE)
    sessions = data["sessions"][:limit]
    if not sessions:
        print("No hay sesiones guardadas aun.")
        return
    for s in sessions:
        print(f"\n--- Sesion #{s['id']} -- {s['fecha'][:10]} -- {s['proyecto']} ---")
        for agente, veredicto in s.get("veredictos", {}).items():
            print(f"  {agente}: {veredicto}")
        if s.get("acciones"):
            print(f"  Acciones: {', '.join(s['acciones'])}")


def update_project(project_id, campo, valor):
    data = load_json(PROJECTS_FILE)
    for p in data["projects"]:
        if p["id"] == project_id:
            # Intenta convertir a numero si aplica
            try:
                valor = int(valor)
            except (ValueError, TypeError):
                pass
            p[campo] = valor
            data["last_updated"] = datetime.now().isoformat()
            save_json(PROJECTS_FILE, data)
            print(f"[OK] Proyecto '{project_id}' actualizado: {campo} = {valor}")
            return
    print(f"[ERROR] Proyecto '{project_id}' no encontrado.")


def show_projects():
    data = load_json(PROJECTS_FILE)
    print(f"\nProyecto prioritario: {data.get('proyecto_prioritario', 'no definido')}")
    print(f"Objetivo 90 dias: {data.get('objetivo_90_dias', '')}\n")
    for p in data["projects"]:
        print(f"  {p['id']} -- {p.get('nombre', 'sin nombre')}")
        print(f"   Estado: {p.get('estado')} | MVP: {p.get('mvp_listo')} | Clientes pagando: {p.get('clientes_pagando', 0)}")
        if p.get("problema_principal"):
            print(f"   Problema: {p['problema_principal']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gestion de memoria del consejo asesor")
    subparsers = parser.add_subparsers(dest="command")

    # save-session
    sp = subparsers.add_parser("save-session")
    sp.add_argument("--proyecto", required=True)
    sp.add_argument("--veredictos", required=True, help="JSON string con veredictos por agente")
    sp.add_argument("--acciones", help="JSON array de acciones acordadas")

    # load-sessions
    lp = subparsers.add_parser("load-sessions")
    lp.add_argument("--limit", type=int, default=5)

    # update-project
    up = subparsers.add_parser("update-project")
    up.add_argument("--id", required=True)
    up.add_argument("--campo", required=True)
    up.add_argument("--valor", required=True)

    # show-projects
    subparsers.add_parser("show-projects")

    args = parser.parse_args()

    if args.command == "save-session":
        veredictos = json.loads(args.veredictos)
        acciones = json.loads(args.acciones) if args.acciones else []
        save_session(args.proyecto, veredictos, acciones)
    elif args.command == "load-sessions":
        load_sessions(args.limit)
    elif args.command == "update-project":
        update_project(args.id, args.campo, args.valor)
    elif args.command == "show-projects":
        show_projects()
    else:
        parser.print_help()
