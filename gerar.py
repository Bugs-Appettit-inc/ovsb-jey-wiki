#!/usr/bin/env python3
"""Gera a wiki estática do OvsbOS-Jey (estilo Arch) a partir de docs/fases/*.md."""
import html, re, glob, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FASES = sorted(glob.glob(os.path.join(ROOT, "docs/fases/fase-*.md")))

def inline(s):
    s = html.escape(s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{link(m.group(2))}">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s

def link(u):
    if u.endswith("README.md"): return "index.html"
    m = re.search(r"(fase-\d+)\.md", u)
    if m: return m.group(1) + ".html"
    if u.endswith("ROADMAP.md"): return "index.html#proximos"
    return u

def md2html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells): rows.append(cells)
                i += 1
            out.append("<table>" + "".join(
                "<tr>" + "".join(f"<{'th' if r==0 else 'td'}>{inline(c)}</{'th' if r==0 else 'td'}>" for c in row) + "</tr>"
                for r, row in enumerate(rows)) + "</table>")
            continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        m = re.match(r"(#{1,3}) (.*)", ln)
        if m:
            lvl = len(m.group(1)); out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>"); i += 1; continue
        if ln.strip():
            out.append(f"<p>{inline(ln)}</p>")
        i += 1
    return "\n".join(out)

def titulo(md):
    m = re.search(r"^# (.+)", md, re.M)
    return m.group(1) if m else "OvsbOS-Jey"

def sidebar(atual=""):
    items = ['<li><a href="index.html">Página principal</a></li>']
    for f in FASES:
        slug = os.path.splitext(os.path.basename(f))[0]
        t = titulo(open(f, encoding="utf-8").read())
        cls = ' class="atual"' if slug == atual else ""
        items.append(f'<li{cls}><a href="{slug}.html">{html.escape(t)}</a></li>')
    return "<nav><h2>Conteúdo</h2><ul>" + "".join(items) + "</ul></nav>"

def pagina(title, corpo, atual=""):
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — OvsbOS-Jey Wiki</title>
<link rel="stylesheet" href="style.css"></head><body>
<header><a class="logo" href="index.html">OvsbOS-Jey</a><span>wiki do projeto</span></header>
<div class="wrap">{sidebar(atual)}<main>{corpo}
<footer><p>OvsbOS-Jey — sistema Java próprio, GPLv3. HotSpot/OpenJDK é GPLv2 com exceção de classpath, programa separado em ring 3. Atualizado em 2026-12-15.</p></footer>
</main></div></body></html>"""

# páginas por fase
for f in FASES:
    slug = os.path.splitext(os.path.basename(f))[0]
    md = open(f, encoding="utf-8").read()
    open(os.path.join(ROOT, slug + ".html"), "w", encoding="utf-8").write(pagina(titulo(md), md2html(md), slug))

# índice
prints = [("print-lwjgl-gl-guest.png","LWJGL + Mesa virgl no guest QEMU: triângulo GLSL 330, GL 4.0 core (virgl, não é metal)"),("print-mesa-virgl.png","Mesa virgl executando no guest"),("print-virgl-syscall.png","Syscalls virgl do kernel, clear com readback"),("print-jdistro.png","JDistro sobre Swing no QEMU"),("print-lwjgl-shim.png","Shim GLFW do LWJGL no host, framebuffer software (não é OpenGL, Mesa nem guest)"),("print-lg-frente.png","Desktop Looking Glass"),("print-gl.png","OpenGL software"),
("print-arquivos.png","Arquivos"),("print-editor.png","Editor"),("print-navegador.png","Navegador JTidy"),
("print-thinlet.png","Thinlet original"),("print-swing.png","Swing"),("print-lobo.png","Lobo/Cobra"),
("print-jogo.png","Jogo"),("print-splash.png","Splash"),("print-lg-verso.png","Verso da janela")]
galeria = "".join(f'<figure><img src="assets/{p}" alt="{c}"><figcaption>{c}</figcaption></figure>' for p, c in prints)
def status(md):
    m = re.search(r"^\| Status \| (.+) \|$", md, re.M)
    return m.group(1) if m else "concluída"
lista = "".join(
    f'<li><a href="{os.path.splitext(os.path.basename(f))[0]}.html">{html.escape(titulo(open(f,encoding="utf-8").read()))}</a> — {html.escape(status(open(f,encoding="utf-8").read()))}</li>'
    for f in FASES)
corpo = f"""<h1>OvsbOS-Jey</h1>
<p>Sistema operacional Java próprio: kernel mínimo, JVM própria na trilha i386 e
<strong>HotSpot 27 de verdade em ring 3</strong> na trilha x86_64, com JIT C1/C2, G1, Swing de verdade
e JDistro original com tela, mouse e teclado provados no QEMU. O LWJGL 3.3.2 já roda no guest: smoke com Mesa virgl e GL 4.0 core provado no QEMU (Fase 21); menu Minecraft ainda pendente.
Meta final declarada: ver o Minecraft abrindo, só cópia legítima, sem data prometida.</p>
<img class="hero" src="assets/print-jdistro.png" alt="JDistro sobre Swing no OvsbOS-Jey pelo QEMU">
<table><tr><th>Campo</th><th>Valor</th></tr>
<tr><td>Fases documentadas</td><td>{len(FASES)}, cada uma com documento e prova</td></tr>
<tr><td>HotSpot</td><td>OpenJDK 27, 1121/1121 objetos, link com 0 símbolos indefinidos</td></tr>
<tr><td>Hello</td><td>Java em ring 3 no QEMU, HELLO OK na serial</td></tr>
<tr><td>JIT/GC</td><td>C1→C2 (tier 2→4) e G1 coletando, soma igual à do host</td></tr>
<tr><td>Desktop</td><td>JDistro 0.38 original sobre Swing, 1024×768, mouse e teclado PS/2 no QEMU</td></tr>
<tr><td>LWJGL</td><td>3.3.2 no guest: HotSpot + Mesa virgl, GL 4.0 core no QEMU; não é metal, menu Minecraft pendente</td></tr>
<tr><td>Licença</td><td>GPLv3; HotSpot GPLv2+CE como programa separado</td></tr></table>
<p><strong>Correção:</strong> JDK 27 não é LTS (suporte até março/2027); LTS atual é o 25, próximo é o 29.</p>
<h2>Documentos por fase</h2><ul>{lista}</ul>
<h2>Prints reais (QEMU e host — a legenda diz qual)</h2><div class="galeria">{galeria}</div>
<h2 id="proximos">Próximos passos</h2><ul>
<li>Classlib completa além de java.base e processos isolados ao mesmo tempo</li>
<li>Dirty-rect, resize/foco e BuExplorer listando no guest</li>
<li>Disco, rede, som, GL de verdade e hardware real fora do QEMU</li>
<li>Arena maior + heap Java de 1,5–2 GB e regressão completa no mesmo boot</li>
<li>Teto de recursos virgl maior + present por flip; /dados na JVM + JeyFS v2</li>
<li>Som real, USB HID e Mesa crocus no metal (Intel HD 2500)</li>
<li>Menu do Minecraft 1.20.4 com cópia legítima; só depois singleplayer jogável</li></ul>
<h2>O que ainda não existe</h2><ul>
<li>Minecraft, app Java qualquer, som real e GPU de verdade no metal; LWJGL no guest já roda no QEMU</li>
<li>Desktop pronto para uso diário: startup guest ainda leva 42–50 s no TCG</li>
<li>Variante enxuta do HotSpot (só C1+C2, Serial+G1, CDS) na próxima build limpa</li></ul>"""
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(pagina("Página principal", corpo))
print("gerado:", len(FASES), "fases + index")
