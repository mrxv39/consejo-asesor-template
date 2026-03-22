# Consejo Asesor Template

Tu equipo directivo virtual en un `git clone`. 6 agentes especializados que analizan tu negocio desde inversión, marketing, operaciones, ventas, finanzas y vigilancia de mercado.

Funciona 100% con [Claude Code](https://docs.anthropic.com/en/docs/claude-code) — sin API keys, sin dependencias externas.

## Agentes

| Agente | Especialidad | Estilo |
|--------|-------------|--------|
| **Ricardo Valls** — Socio Inversor | Viabilidad, ROI, riesgo | Directo, sin filtros |
| **Sofía Mendez** — Dir. Marketing | Go-to-market, ICP, canales | Creativa + datos, presupuesto cero |
| **Carlos Fuentes** — Dir. Operaciones | Ejecución, priorización | Ex-McKinsey, diagnóstico brutal |
| **Marco Torres** — Mentor Ventas | Primeros clientes, scripts | Empático, tácticas concretas |
| **Elena Ríos** — CFO | Pricing, márgenes, break-even | Analítica, flujo de caja primero |
| **Laura Chen** — Vigilante Mercado | Competidores, 80% ya existe? | Escéptica, anti coste hundido |

## Quick Start

### 1. Clona el repositorio

```bash
git clone https://github.com/mrxv39/consejo-asesor-template.git
cd consejo-asesor-template
```

### 2. Edita tu contexto

Abre `CLAUDE.md` y rellena tus datos:

```markdown
## Quién soy
Soy un desarrollador freelance en Madrid con 3 proyectos en marcha...

## Mis proyectos activos
- **MiSaaS**: Herramienta de inventario para comercios — MVP listo, 0 clientes
- **AppFitness**: App de rutinas de gym — En desarrollo (70%)
```

### 3. Actualiza tus proyectos (opcional)

Edita `memory/projects.json` directamente o usa la CLI:

```bash
python tools/memory.py update-project --id "mi-saas" --campo estado --valor "MVP listo"
python tools/memory.py show-projects
```

### 4. Lanza Claude Code

```bash
claude
```

Y pregunta:

```
Analiza mi proyecto MiSaaS con todo el consejo
```

## Ejemplos de prompts

Estos prompts funcionan especialmente bien con el sistema:

```
Analiza mi proyecto [X] con todo el consejo
```

```
¿Qué proyecto debería priorizar y por qué?
```

```
¿Qué diría Marco Torres sobre cómo estoy vendiendo?
```

```
Elena, ¿qué precio debería cobrar por [mi producto]?
```

```
Laura, ¿existe algo que ya haga lo que estoy construyendo con [proyecto]?
```

```
Ricardo, ¿invertirías en [mi proyecto]? Sé brutalmente honesto.
```

```
Sofía, tengo 0 euros de presupuesto. ¿Cómo consigo mis primeros usuarios?
```

## Estructura del proyecto

```
consejo-asesor-template/
├── CLAUDE.md              ← TU contexto (edita esto primero)
├── agents/
│   ├── inversor.md        ← Ricardo Valls
│   ├── marketing.md       ← Sofía Mendez
│   ├── operaciones.md     ← Carlos Fuentes
│   ├── ventas.md          ← Marco Torres
│   ├── cfo.md             ← Elena Ríos
│   └── vigilante.md       ← Laura Chen
├── memory/
│   ├── projects.json      ← Estado de tus proyectos
│   └── sessions.json      ← Historial de sesiones (automático)
├── tools/
│   ├── memory.py          ← CLI para gestionar memoria
│   └── search.py          ← Búsqueda web (DuckDuckGo, sin API key)
├── index.html             ← Organigrama visual (abre en navegador)
├── LICENSE                ← MIT
└── .gitignore
```

## Herramientas incluidas

### Memoria (`tools/memory.py`)

Guarda contexto entre sesiones para que los agentes recuerden lo que se discutió antes.

```bash
# Ver estado de proyectos
python tools/memory.py show-projects

# Ver historial de sesiones
python tools/memory.py load-sessions --limit 5

# Actualizar un campo de un proyecto
python tools/memory.py update-project --id "mi-saas" --campo clientes_pagando --valor 3

# Guardar sesión manualmente
python tools/memory.py save-session \
  --proyecto "mi-saas" \
  --veredictos '{"inversor": "Viable si consigues 10 clientes en 30 dias", "ventas": "Habla con 5 personas esta semana"}' \
  --acciones '["Contactar 5 potenciales clientes", "Definir pricing"]'
```

### Búsqueda web (`tools/search.py`)

Los agentes pueden buscar competidores, precios de mercado, tendencias, etc.

```bash
python tools/search.py "competidores de software de inventario para comercios"
python tools/search.py "precio medio SaaS B2B España 2025"
```

Usa DuckDuckGo Instant Answer API — no requiere API key ni cuenta.

## Personalizar agentes

### Editar un agente existente

Los agentes están en `agents/`. Cada archivo `.md` define:

- **Identidad**: quién es y su experiencia
- **Estilo**: cómo se comunica
- **Framework de análisis**: las 5 preguntas que siempre hace
- **Formato de respuesta**: estructura de su output
- **Lo que NO hace**: límites del personaje

Edita cualquier archivo para ajustar la personalidad o el enfoque.

### Añadir un nuevo agente

1. Crea un archivo en `agents/` (ej: `agents/legal.md`)
2. Sigue la misma estructura que los existentes
3. Añade la entrada en la tabla de `CLAUDE.md`

Ejemplo de agente nuevo:

```markdown
# Ana Morales — Asesora Legal

## Identidad
Soy Ana Morales, abogada especializada en startups y propiedad intelectual...

## Mi formato de respuesta
- Análisis del riesgo legal principal
- Termino siempre con: **Veredicto legal:** [una frase]
```

## Cómo funciona la memoria

El sistema tiene dos archivos de memoria:

**`memory/projects.json`** — Estado actual de tus proyectos. Edítalo directamente o con `tools/memory.py`. Los agentes lo leen para tener contexto sobre en qué estás trabajando.

**`memory/sessions.json`** — Historial de sesiones del consejo. Se llena automáticamente cuando Claude guarda una sesión. Los agentes lo leen para recordar qué se discutió antes y dar seguimiento a las acciones acordadas.

La memoria persiste entre conversaciones de Claude Code, así que puedes cerrar y volver días después y los agentes recordarán el contexto.

## Organigrama visual

Abre `index.html` en tu navegador para ver el organigrama interactivo del consejo:

- Dark theme
- Cards con los 6 agentes y sus roles
- Sección de proyectos activos
- Responsive, funciona en móvil

Edita el HTML directamente para poner tu nombre y tus proyectos reales.

## Requisitos

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) instalado
- Python 3.7+ (para las herramientas)
- Sin dependencias externas (todo usa Python stdlib)

## Tips

- **Sé específico** al presentar tus proyectos — cuantos más datos des, mejores los análisis
- **Pide que disienten** — las mejores ideas salen cuando los agentes no están de acuerdo
- **Guarda las sesiones** — la memoria acumulada hace que los análisis mejoren con el tiempo
- **Un proyecto a la vez** — los análisis son más profundos cuando te enfocas
- **Usa a Laura Chen** — antes de construir algo nuevo, pregúntale si ya existe

## Licencia

MIT — Usa, modifica y comparte libremente.
