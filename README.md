# Asistente PACA — Ley 20/2009 (LAMB)

Migración de `cce-ops/asistente-paca` (HTML/CSS/JS estático) a la plantilla
`lamb-tool-template`: **Python 3.12 + FastAPI + Jinja2 + SQLite + LTI 1.1**.

Clasifica una actividad industrial según la Ley 20/2009 (PACA) de Cataluña y
lista la documentación mínima según el régimen de intervención administrativa.

## Funciones (todas las del original)

- **Clasificador**: tipo de proyecto (actividad vs instalación) → sector → actividad concreta → régimen, con ficha de resultados (anexo, autoridad, control y documentación mínima).
- **Explorador de anexos** I.1, I.2, I.3, II y III (248 actividades) con búsqueda y filtros por anexo y régimen; al pulsar una actividad salta al clasificador.
- **Documentación mínima** por Autorización, Licencia y Comunicación con casillas e impresión/PDF.
- **Referencias** a la Ley 20/2009 y explicación de los 4 regímenes (art. 7).
- Aviso de que la clasificación definitiva corresponde a la administración competente.

## Estructura

| Módulo | Contenido |
|--------|-----------|
| `app/tools/paca_data.py` | 248 actividades de los anexos (convertido de data.js) |
| `app/tools/paca_logic.py` | Clasificador, búsquedas y documentación por régimen |
| `app/routers/tools.py` | Rutas `/demo/*` y `/tools/*` |

## Puesta en marcha

```bash
cp .env.example .env
set -a; . .env; set +a
uvicorn app.main:app --host 127.0.0.1 --port 8080
```

Prueba sin LMS: `http://localhost:8080/demo/paca`.

## Licencia

GPL-3.0 (plantilla LAMB).
