#!/usr/bin/env python3
"""Genera el devblog en español (index.html), inglés (en/) y portugués (pt/).

Uso: python3 -I generar.py
Los datos de los proyectos están en proyectos.json; los estilos, en estilo.css.
Para actualizar la página: cambiar proyectos.json, correr este script y hacer commit.
"""
import html
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
URL = "https://chuta7x.github.io/devblog/"
IDIOMAS = {"es": "", "en": "en/", "pt": "pt/"}  # código -> carpeta

UI = {
    "es": {
        "titulo": "Ports a PS Vita y Switch",
        "eyebrow": "Devblog · actualizado el {fecha}",
        "h1": "Ports a PS Vita y Nintendo Switch: dónde va cada proyecto",
        "desc": "Estado de los ports y recompilaciones de juegos a PS Vita y Nintendo Switch de CHUTA7X.",
        "estados": {"vita": "Corriendo en Vita · no público", "publicado": "Publicado", "desarrollo": "En desarrollo", "pausa": "En pausa",
                    "switch": "Corriendo en Switch · no público", "cancelado": "Cancelado"},
        "leyenda": {"vita": "Corriendo en Vita (no público)", "switch": "Corriendo en Switch (no público)", "publicado": "Publicado", "desarrollo": "En desarrollo", "pausa": "En pausa", "cancelado": "Cancelado"},
        "origen": {"android": "Port directo de Android", "pc": "Recompilación de PC", "ps2": "Recompilación de PS2",
                   "fuente": "Port de PC · código KisakCOD"},
        "secciones": {"switch": "Nintendo Switch", "principal": "PS Vita", "desarrollo": "En desarrollo", "pausa": "En pausa", "cancelado": "Cancelados"},
        "sello": "Cancelado",
        "fase": "Fase",
        "fases": "Fases: análisis · arranca · jugable · optimizando · publicado",
        "fisicas": "Pruebas en consolas físicas, no en emulador",
        "hecho": "Hecho por",
        "redes": "Sígueme",
        "idioma": "Idioma",
        "logo": "Logo de CHUTA7X: una PS Vita con alas",
    },
    "en": {
        "titulo": "PS Vita & Switch Ports",
        "eyebrow": "Devblog · updated {fecha}",
        "h1": "PS Vita & Nintendo Switch ports: where each project stands",
        "desc": "Status of CHUTA7X's game ports and recompilations for PS Vita and Nintendo Switch.",
        "estados": {"vita": "Running on Vita · not public", "publicado": "Released", "desarrollo": "In development", "pausa": "On hold",
                    "switch": "Running on Switch · not public", "cancelado": "Cancelled"},
        "leyenda": {"vita": "Running on Vita (not public)", "switch": "Running on Switch (not public)", "publicado": "Released", "desarrollo": "In development", "pausa": "On hold", "cancelado": "Cancelled"},
        "origen": {"android": "Direct Android port", "pc": "PC recompilation", "ps2": "PS2 recompilation",
                   "fuente": "PC port · KisakCOD source"},
        "secciones": {"switch": "Nintendo Switch", "principal": "PS Vita", "desarrollo": "In development", "pausa": "On hold", "cancelado": "Cancelled"},
        "sello": "Cancelled",
        "fase": "Stage",
        "fases": "Stages: analysis · boots · playable · optimizing · released",
        "fisicas": "Tested on real consoles, not on an emulator",
        "hecho": "Made by",
        "redes": "Follow me",
        "idioma": "Language",
        "logo": "CHUTA7X logo: a PS Vita with wings",
    },
    "pt": {
        "titulo": "Ports para PS Vita e Switch",
        "eyebrow": "Devblog · atualizado em {fecha}",
        "h1": "Ports para PS Vita e Nintendo Switch: em que pé está cada projeto",
        "desc": "Status dos ports e recompilações de jogos para PS Vita e Nintendo Switch de CHUTA7X.",
        "estados": {"vita": "Rodando no Vita · não público", "publicado": "Publicado", "desarrollo": "Em desenvolvimento", "pausa": "Em pausa",
                    "switch": "Rodando no Switch · não público", "cancelado": "Cancelado"},
        "leyenda": {"vita": "Rodando no Vita (não público)", "switch": "Rodando no Switch (não público)", "publicado": "Publicado", "desarrollo": "Em desenvolvimento", "pausa": "Em pausa", "cancelado": "Cancelado"},
        "origen": {"android": "Port direto de Android", "pc": "Recompilação de PC", "ps2": "Recompilação de PS2",
                   "fuente": "Port de PC · código KisakCOD"},
        "secciones": {"switch": "Nintendo Switch", "principal": "PS Vita", "desarrollo": "Em desenvolvimento", "pausa": "Em pausa", "cancelado": "Cancelados"},
        "sello": "Cancelado",
        "fase": "Fase",
        "fases": "Fases: análise · inicia · jogável · otimizando · publicado",
        "fisicas": "Testado em consoles reais, não em emulador",
        "hecho": "Feito por",
        "redes": "Me siga",
        "idioma": "Idioma",
        "logo": "Logo de CHUTA7X: um PS Vita com asas",
    },
}

CLASE_ESTADO = {"vita": "s-ok", "switch": "s-sw", "publicado": "s-pub", "desarrollo": "s-dev", "pausa": "s-pause", "cancelado": "s-cancel"}
CLASE_ORIGEN = {"android": "and", "pc": "pc", "ps2": "ps2", "fuente": "src"}

# Iconos sencillos (24x24, color del texto)
ICONO = {
    "youtube": '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9l5 3-5 3z" fill="var(--panel)"/>',
    "x": '<path d="M4 4l16 16M20 4L4 20" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" fill="none"/>',
    "reddit": '<circle cx="12" cy="14" r="7"/><circle cx="17.5" cy="5" r="2"/><path d="M12 7l1.5-4 4 2" stroke="currentColor" stroke-width="1.4" fill="none"/>'
              '<circle cx="9.3" cy="13.5" r="1.3" fill="var(--panel)"/><circle cx="14.7" cy="13.5" r="1.3" fill="var(--panel)"/>',
    "cafe": '<path d="M5 8h12l-1.3 12H6.3z"/><rect x="4" y="5" width="14" height="3" rx="1"/><path d="M17 11h1.5a2.5 2.5 0 010 5H16.6" stroke="currentColor" stroke-width="1.8" fill="none"/>',
    "github": '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="9" r="2.5"/>'
              '<path d="M6 8.5v7M18 11.5c0 4-6 3-11 5" stroke="currentColor" stroke-width="2" fill="none"/>',
}
REDES = [
    ("youtube", "YouTube", "youtube.com/@CHUTA7X", "https://www.youtube.com/@CHUTA7X"),
    ("x", "X", "@chuta141", "https://x.com/chuta141"),
    ("reddit", "Reddit", "r/RealRacingVita", "https://www.reddit.com/r/RealRacingVita/"),
    ("reddit", "Reddit", "u/chutA7X", "https://www.reddit.com/user/chutA7X/"),
    ("cafe", "Buy Me a Coffee", "buymeacoffee.com/chuta7x", "https://buymeacoffee.com/chuta7x"),
    ("github", "GitHub", "github.com/CHUTA7X", "https://github.com/CHUTA7X"),
]

e = html.escape


def t(valor, lang):
    """Devuelve el texto en el idioma pedido (o el valor tal cual si es igual en todos)."""
    return valor[lang] if isinstance(valor, dict) else valor


def icono(nombre):
    return f'<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">{ICONO[nombre]}</svg>'


def tarjeta(p, lang, ui, pos):
    principal = p["seccion"] in ("principal", "switch")
    partes = []
    clase = {"pausa": "card paused", "cancelado": "card cancel"}.get(p["estado"], "card")
    partes.append(f'<article class="{clase}">')
    if p["estado"] == "cancelado":
        partes.append(f'  <div class="sello" aria-hidden="true"><span>{e(ui["sello"])}</span></div>')
    partes.append('  <div class="top">')
    num = f'<div class="pos">{pos:02d}</div>' if principal else ""
    partes.append(f'    <div>{num}<div class="name">{e(t(p["nombre"], lang))}</div>'
                  f'<span class="tag {CLASE_ORIGEN[p["origen"]]}">{e(ui["origen"][p["origen"]])}</span></div>')
    partes.append(f'    <span class="pill {CLASE_ESTADO[p["estado"]]}">{e(ui["estados"][p["estado"]]).replace(" · ", " <br>")}</span>')
    partes.append('  </div>')
    if "motivo" in p:
        partes.append(f'  <div class="motivo"><b>{e(ui["sello"])}:</b> {e(t(p["motivo"], lang))}</div>')
    if "nota" in p:
        partes.append(f'  <div class="nota">{e(t(p["nota"], lang))}</div>')
    partes.append(f'  <div class="stat"><span class="big">{e(t(p["grande"], lang))}</span>'
                  f'<span class="unit">{e(t(p["unidad"], lang))}</span></div>')
    puntos = "".join(f"<li>{e(x)}</li>" for x in p["puntos"][lang])
    if "siguiente" in p:
        puntos += f'<li class="next">{e(t(p["siguiente"], lang))}</li>'
    partes.append(f"  <ul>{puntos}</ul>")
    if principal:
        pub = " pub" if p["estado"] == "publicado" else ""
        barras = "".join('<i class="on"></i>' if i < p["fase"] else "<i></i>" for i in range(5))
        partes.append(f'  <div class="track"><div class="steps{pub}">{barras}</div>'
                      f'<div class="steplabel"><span>{e(ui["fase"])}</span><b>{e(t(p["fase_texto"], lang))}</b></div></div>')
    if "credito" in p:
        partes.append(f'  <div class="credit">{e(t(p["credito"], lang))}</div>')
    partes.append("</article>")
    return "\n".join(partes)


def pagina(datos, lang):
    ui = UI[lang]
    sub = "../" if IDIOMAS[lang] else ""
    alternos = "\n".join(
        f'<link rel="alternate" hreflang="{c}" href="{URL}{d}">' for c, d in IDIOMAS.items()
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{URL}">'
    actual = ' aria-current="page"'
    idiomas = "".join(
        f'<a href="{(sub + d) or "./"}" lang="{c}"{actual if c == lang else ""}>{c.upper()}</a>'
        for c, d in IDIOMAS.items()
    )
    leyenda = "".join(
        f'<span class="{CLASE_ESTADO[k]}"><i class="dot"></i><span style="color:var(--muted)">{e(v)}</span></span>'
        for k, v in ui["leyenda"].items()
    )
    redes = "".join(
        f'<a class="red" href="{u}" rel="me noopener" target="_blank" aria-label="{e(n)}: {e(txt)}">{icono(i)}<span>{e(txt)}</span></a>'
        for i, n, txt, u in REDES
    )

    secciones = []
    for clave in ("switch", "principal", "desarrollo", "pausa", "cancelado"):
        grupo = [p for p in datos["proyectos"] if p["seccion"] == clave]
        if not grupo:
            continue
        grande = clave in ("switch", "principal")
        clase = "grid" if grande else "grid small"
        secciones.append(f'<h2 id="{clave}">{e(ui["secciones"][clave])}</h2>\n<section class="{clase}" aria-label="{e(ui["secciones"][clave])}">\n'
                         + "\n".join(tarjeta(p, lang, ui, i + 1 if grande else 0) for i, p in enumerate(grupo)) + "\n</section>")

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(ui["titulo"])}</title>
<meta name="description" content="{e(ui["desc"])}">
<meta property="og:title" content="{e(ui["titulo"])}">
<meta property="og:description" content="{e(ui["desc"])}">
<meta property="og:image" content="{URL}logo.png">
<meta property="og:url" content="{URL}{IDIOMAS[lang]}">
{alternos}
<link rel="icon" type="image/png" href="{sub}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap">
<link rel="stylesheet" href="{sub}estilo.css">
</head>
<body>
<div class="wrap">
  <header>
    <div class="marca">
      <img class="logo" src="{sub}logo.png" width="490" height="268" alt="{e(ui["logo"])}">
      <div>
        <div class="eyebrow">{e(ui["eyebrow"].format(fecha=datos["actualizado"][lang]))}</div>
        <h1>{e(ui["h1"])}</h1>
      </div>
    </div>
    <div class="side">
      <nav class="langs" aria-label="{e(ui["idioma"])}">{idiomas}</nav>
      <div class="legend">{leyenda}</div>
    </div>
  </header>
  <nav class="redes" aria-label="{e(ui["redes"])}">{redes}</nav>

{chr(10).join(secciones)}

  <footer>
    <span>{e(ui["fases"])}</span>
    <span>{e(ui["fisicas"])}</span>
    <span>{e(ui["hecho"])} <a href="https://github.com/CHUTA7X">CHUTA7X</a></span>
  </footer>
</div>
</body>
</html>
"""


def main():
    datos = json.loads((RAIZ / "proyectos.json").read_text(encoding="utf-8"))
    for lang, carpeta in IDIOMAS.items():
        destino = RAIZ / carpeta / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(datos, lang), encoding="utf-8")
        print("escrito", destino.relative_to(RAIZ))


if __name__ == "__main__":
    main()
