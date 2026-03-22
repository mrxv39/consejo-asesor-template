"""
search.py — Busqueda web para los agentes del consejo.
Permite a los agentes buscar informacion de mercado, competidores, precios, etc.

Uso:
    python tools/search.py "competidores de [mi producto]"
    python tools/search.py "precio medio SaaS B2B 2025"
    python tools/search.py "como encontrar primeros clientes para [nicho]"
"""

import sys
import urllib.request
import urllib.parse
import json


def search(query, num_results=5):
    """
    Busqueda usando DuckDuckGo Instant Answer API (sin clave de API requerida).
    Para busquedas mas avanzadas, reemplazar con Serper, Brave Search API, etc.
    """
    encoded = urllib.parse.quote(query)
    url = f"https://api.duckduckgo.com/?q={encoded}&format=json&no_html=1&skip_disambig=1"

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "consejo-asesor/1.0"})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())

        results = []

        # Respuesta abstracta principal
        if data.get("AbstractText"):
            results.append({
                "titulo": data.get("Heading", "Resultado principal"),
                "texto": data["AbstractText"],
                "url": data.get("AbstractURL", ""),
            })

        # Resultados relacionados
        for item in data.get("RelatedTopics", [])[:num_results]:
            if isinstance(item, dict) and item.get("Text"):
                results.append({
                    "titulo": item.get("FirstURL", "").split("/")[-1].replace("_", " "),
                    "texto": item["Text"],
                    "url": item.get("FirstURL", ""),
                })

        return results

    except Exception as e:
        return [{"error": str(e), "nota": "Verifica tu conexion a internet"}]


def format_results(results, query):
    print(f"\nBusqueda: {query}\n{'=' * 50}")
    if not results:
        print("Sin resultados.")
        return
    for i, r in enumerate(results, 1):
        if "error" in r:
            print(f"Error: {r['error']}")
            continue
        print(f"\n{i}. {r.get('titulo', 'Sin titulo')}")
        print(f"   {r.get('texto', '')[:200]}...")
        if r.get("url"):
            print(f"   -> {r['url']}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python tools/search.py 'tu busqueda aqui'")
        sys.exit(1)

    query = " ".join(sys.argv[1:])
    results = search(query)
    format_results(results, query)
