"""Builds the README's SVGs in the portfolio's style. Run: python3 assets/make.py
Edit PROJECTS / STACK below, re-run, commit the SVGs."""
from html import escape
from pathlib import Path

INK, INK2, LINE, PAPER, MUTED, LIME = '#0b0d0c', '#151917', '#2a302d', '#eef0ea', '#9aa39d', '#c6f432'
DISPLAY = "'Space Grotesk', 'Segoe UI', system-ui, -apple-system, sans-serif"
BODY = "'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
MONO_W = 0.6  # monospace glyph width per px of font size; pills are sized from it
OUT = Path(__file__).parent

PROJECTS = [  # (repo, title, type, two summary lines)
    ('agnosticAnomaly', 'agnosticAnomaly', 'Computer Vision', ('Few-shot defect detection with frozen', 'DINOv2 patch memory. Beat WACV 2025.')),
    ('efficient-inference-cv', 'Efficient Inference CV', 'Computer Vision', ('Async CV model serving at 277 req/s:', 'FastAPI, Redis, dynamic batching.')),
    ('ResearchFlow_AI', 'ResearchFlow AI', 'LLMs & NLP', ('Multi-agent LangGraph pipeline that', 'turns questions into validated reports.')),
    ('deep-cnn-chest-xray', 'Chest X-ray CNN', 'Computer Vision', ('Deep CNN that detects pneumonia', 'from chest X-rays.')),
    ('genAiA2', 'genAiA2', 'Generative AI', ('Denoising autoencoder and', 'CycleGAN experiments.')),
    ('BarNap', 'BarNap', 'Mac Apps', ('Menu bar app that turns', 'the Touch Bar off.')),
]
STACK = [
    ('Vision', ['PyTorch', 'YOLO', 'RT-DETR', 'SAM', 'DINOv2', 'OpenCV', 'ONNX']),
    ('Serving', ['Python', 'FastAPI', 'gRPC', 'Redis', 'Docker']),
]
BOT = f'''<line x1="32" y1="12" x2="32" y2="5" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
<circle cx="32" cy="5" r="4" fill="{LIME}" stroke="{INK}" stroke-width="2"/>
<rect x="6" y="12" width="52" height="48" rx="20" fill="{INK}"/>
<circle cx="32" cy="36" r="17" fill="#2a302c" stroke="{PAPER}" stroke-width="2.5"/>
<circle cx="32" cy="36" r="10" fill="{LIME}"/><circle cx="32" cy="36" r="4.5" fill="{INK}"/>
<circle cx="35" cy="32.5" r="2" fill="{PAPER}"/>'''


def svg(w: int, h: int, body: str, label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
            f'<defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="1.2" fill="{LINE}"/></pattern></defs>'
            f'{body}</svg>\n')


def pill(x: float, y: float, text: str, size: int, fill: str, color: str, stroke: str = 'none') -> tuple[str, float]:
    """A rounded label; returns (markup, width) so callers can lay pills out in a row."""
    pad = size * 0.9
    w = len(text) * size * MONO_W + 2 * pad
    h = size * 2
    return (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{stroke}"/>'
            f'<text x="{x + pad}" y="{y + h * 0.68:.1f}" font-family="{MONO}" font-size="{size}" font-weight="600" '
            f'letter-spacing="0" fill="{color}">{escape(text)}</text>', w)


def header() -> str:
    w, h = 900, 330
    label, _ = pill(48, 108, 'AI ENGINEER · ISLAMABAD', 13, LIME, INK)
    body = (f'<rect width="{w}" height="{h}" rx="14" fill="{INK}"/><rect width="{w}" height="{h}" rx="14" fill="url(#dots)"/>'
            f'<rect x="48" y="34" width="52" height="52" rx="12" fill="{PAPER}"/>'
            f'<g transform="translate(51.5 37.5) scale(0.7)">{BOT}</g>'
            f'<text x="116" y="67" font-family="{DISPLAY}" font-size="20" font-weight="600" fill="{PAPER}">Muhammad Usman Shaukat</text>'
            f'{label}'
            f'<text font-family="{DISPLAY}" font-size="50" font-weight="700" letter-spacing="-1.5" fill="{PAPER}">'
            f'<tspan x="46" y="198">Vision &amp; AI systems that</tspan><tspan x="46" y="254" fill="{LIME}">actually ship.</tspan></text>'
            f'<text x="48" y="296" font-family="{BODY}" font-size="16" fill="{MUTED}">I train computer vision models, wire up LLM agents, and make them fast and reliable in production.</text>')
    return svg(w, h, body, 'Muhammad Usman Shaukat. AI engineer, Islamabad. Vision and AI systems that actually ship.')


def card(i: int, title: str, kind: str, lines: tuple[str, str]) -> str:
    w, h = 440, 220
    tag, _ = pill(24, 22, kind.upper(), 11, 'none', MUTED, LINE)
    summary = ''.join(f'<tspan x="24" dy="{0 if n == 0 else 22}">{escape(t)}</tspan>' for n, t in enumerate(lines))
    body = (f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{INK2}" stroke="{LINE}"/>{tag}'
            f'<text x="{w - 24}" y="37" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">{i:02d}</text>'
            f'<text x="24" y="118" font-family="{DISPLAY}" font-size="30" font-weight="700" letter-spacing="-0.8" fill="{PAPER}">{escape(title)}</text>'
            f'<text y="148" font-family="{BODY}" font-size="15" fill="{MUTED}">{summary}</text>'
            f'<text x="24" y="200" font-family="{MONO}" font-size="13" font-weight="600" fill="{LIME}">View the code →</text>')
    return svg(w, h, body, f'{title}: {" ".join(lines)}')


def stack() -> str:
    w, row_h = 900, 52
    body = [f'<rect width="{w}" height="{row_h * len(STACK) + 28}" rx="14" fill="{INK}"/>']
    for r, (name, items) in enumerate(STACK):
        y = 22 + r * row_h
        body.append(f'<text x="28" y="{y + 19}" font-family="{MONO}" font-size="13" fill="{MUTED}">{name.upper()}</text>')
        x = 130.0
        for item in items:
            markup, pw = pill(x, y, item, 14, LIME, INK)
            body.append(markup)
            x += pw + 10
    return svg(w, row_h * len(STACK) + 28, ''.join(body), 'Stack: ' + '; '.join(f'{n}: {", ".join(i)}' for n, i in STACK))


if __name__ == '__main__':
    (OUT / 'header.svg').write_text(header())
    (OUT / 'stack.svg').write_text(stack())
    for n, (repo, title, kind, lines) in enumerate(PROJECTS, 1):
        (OUT / f'card-{repo}.svg').write_text(card(n, title, kind, lines))
    for f in sorted(OUT.glob('*.svg')):
        assert f.read_text().startswith('<svg'), f
    print('wrote', len(list(OUT.glob('*.svg'))), 'svgs')
