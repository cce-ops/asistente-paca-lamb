"""Asistente PACA (Ley 20/2009) — rutas demo y LTI."""

from __future__ import annotations

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from .. import sessions
from ..tools import paca_logic as P

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def _ctx(request: Request, demo: bool) -> dict:
    return {"session_token": "demo" if demo else sessions.resolve_session(request)["token"]}


@router.get("/tools", response_class=HTMLResponse)
def tools_page(request: Request):
    return templates.TemplateResponse(request, "paca.html", _ctx(request, False))

@router.get("/demo/paca", response_class=HTMLResponse)
def demo_page(request: Request):
    return templates.TemplateResponse(request, "paca.html", _ctx(request, True))


@router.get("/demo/datos")
def demo_datos():
    return JSONResponse({"ok": True, **P.datos()})


@router.get("/demo/actividades")
def demo_actividades(sector: str = "", q: str = ""):
    return JSONResponse({"items": P.buscar_actividades(sector, q)})


@router.get("/demo/clasificar")
def demo_clasificar(annex: str = "", code: str = ""):
    a = P.find_actividad(annex, code)
    if not a:
        return JSONResponse({"error": "Actividad no encontrada."}, status_code=404)
    return JSONResponse({"ok": True, **P.resultado(a)})


@router.get("/demo/anexos")
def demo_anexos(q: str = "", annex: str = "", regime: str = ""):
    items = P.filtrar_anexos(q, annex, regime)
    return JSONResponse({"items": items[:300], "total": len(items)})
