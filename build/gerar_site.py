#!/usr/bin/env python3
"""Gera o site inteiro: áreas, entregas, artigos, páginas do blog e sitemap.
Uso, na raiz do repositório:  python3 build/gerar_site.py
Dados: build/build.py (áreas e serviços) e build/artigos.py (artigos, vídeos, e-books)."""
import os, re, sys, html, glob, datetime
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as S
from artigos import ARTIGOS, LEGADOS

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = "https://maiconcs7.github.io/cunha.adv/"
E = html.escape
ATUALIZADO = "dezembro de 2026"
DATA_PADRAO = "2026-12-13"
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
AREA_NOME = {a[1]: a[2] for a in S.AREAS}
ASSUNTOS = dict(AREA_NOME, **{"reforma-tributaria": "Reforma Tributária"})
ROTULO = {"artigo": "Ler artigo", "video": "Assistir vídeo", "ebook": "Baixar"}
AREA_LEGADO = {"como-funciona-o-aviso-previo": "trabalhista", "direitos-na-demissao-sem-justa-causa": "trabalhista",
    "saque-do-fgts-e-multa-rescisoria": "trabalhista", "restituicao-do-inss-para-contribuicoes-acima-do-teto": "previdenciario",
    "isencao-imposto-de-renda-molestias-graves": "tributario", "emissao-de-lca-e-lci-para-captacao-de-credito-empresarial": "credito-e-contratos-agrarios"}

def escrever(p, c):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(c)

def minutos(a):
    t = " ".join([a.get(k, "") for k in ("resumo", "oque", "exemplo", "judicial", "negociacao")]
                 + a.get("passos", []) + a.get("erros", []) + [q + " " + r for q, r in a.get("faq", [])])
    return max(1, -(-len(t.split()) // 170))

def data_fmt(iso):
    y, m, d = iso.split("-")
    return f"{int(d):02d} {MESES[int(m) - 1]} {y}"

def itens():
    todos = [dict(a, tipo=a.get("tipo", "artigo"), data=a.get("data", DATA_PADRAO), min=minutos(a), tags=a.get("tags", []))
             for a in reversed(ARTIGOS)]
    todos.sort(key=lambda x: x["data"], reverse=True)
    for slug, cat, t, r, img in LEGADOS:
        if os.path.exists(f"{ROOT}/blog/{slug}.html"):
            todos.append(dict(slug=slug, cat=cat, titulo=t, resumo=r, img=img, tipo="artigo", data=None, min=None,
                              area=AREA_LEGADO.get(slug), tags=[]))
    return todos

def pertence(i, slug):
    return i.get("area") == slug or slug in i.get("tags", [])

def card(i):
    meta = ""
    if i.get("data"):
        m = data_fmt(i["data"]) + (f" · {i['min']} min de leitura" if i["tipo"] != "video" else "")
        meta = f'<p class="card-meta">{m}</p>'
    url = f'/cunha.adv/blog/{i["slug"]}.html'
    img = (f'<a href="{url}" class="article-image-link"><img src="/cunha.adv/img/blog_destaques/{i["img"]}" alt="" '
           f'class="article-image" loading="lazy"></a>') if i.get("img") else ""
    assunto = " ".join(filter(None, [i.get("area")] + i.get("tags", [])))
    busca = E((i["titulo"] + " " + i["resumo"] + " " + i["cat"]).lower())
    return (f'                    <article class="article-card" data-assunto="{assunto}" data-busca="{busca}">{img}<div class="article-content">'
            f'<span class="category-tag">{E(i["cat"])}</span>{meta}'
            f'<h2 class="article-title"><a href="{url}">{E(i["titulo"])}</a></h2>'
            f'<p class="article-summary">{E(i["resumo"])}</p>'
            f'<div class="article-meta"><a href="{url}" class="read-more-link">{ROTULO[i["tipo"]]} <i class="fas fa-arrow-right"></i></a></div>'
            f'</div></article>\n')

def slide(i):
    return '                    <div class="carrossel-item">\n' + card(i) + '                    </div>\n'

def lista_ul(x, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{E(s)}</li>" for s in x) + f"</{tag}>"

def com_blogcss(topo):
    return topo.replace('href="/cunha.adv/css/style.css">', 'href="/cunha.adv/css/style.css">\n    <link rel="stylesheet" href="/cunha.adv/css/blog.css">', 1)

def artigo_html(a):
    p = []
    if a.get("youtube"):
        p.append(f'<div class="video-wrapper"><iframe src="https://www.youtube-nocookie.com/embed/{a["youtube"]}" title="{E(a["titulo"])}" '
                 f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>')
    if a.get("arquivo"):
        p.append(f'<p><a class="btn btn-primary" href="{E(a["arquivo"])}" download><i class="fas fa-download"></i> Baixar material</a></p>')
    if a.get("oque"): p.append(f'<h2>O que é</h2><p>{E(a["oque"])}</p>')
    if a.get("passos"): p.append(f'<h2>Como funciona na prática</h2>{lista_ul(a["passos"], "ol")}')
    if a.get("exemplo"): p.append(f'<h2>Um exemplo simples</h2><p>{E(a["exemplo"])}</p>')
    if a.get("judicial"):
        p.append(f'<h2>Como o advogado atua</h2><div class="como-atua"><div class="como-atua-cols">'
                 f'<div><h4>Na via judicial</h4><p>{E(a["judicial"])}</p></div>'
                 f'<div><h4>Na negociação</h4><p>{E(a["negociacao"])}</p></div></div></div>')
    if a.get("erros"): p.append(f'<h2>Erros comuns</h2>{lista_ul(a["erros"])}')
    if a.get("faq"):
        p.append("<h2>Perguntas frequentes</h2>" + "".join(f"<details><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in a["faq"]))
    ass = [a["area"]] + a.get("tags", [])
    links = ", ".join(f'<a href="/cunha.adv/blog/assunto/{k}.html">{E(ASSUNTOS[k])}</a>' for k in ass)
    corpo = f'''        <section class="pagina-area"><div class="container">
            <p class="voltar"><a href="/cunha.adv/blog/index.html">&larr; Blog</a></p>
            <span class="category-tag">{E(a["cat"])}</span>
            <h1>{E(a["titulo"])}</h1>
            <p class="meta-artigo">Atualizado em {ATUALIZADO} · {minutos(a)} min de leitura</p>
            <div class="em-resumo"><p class="em-resumo-titulo">Em resumo</p><p>{E(a["resumo"])}</p></div>
            <div class="conteudo-area">
                {"".join(p)}
                <p>Assuntos: {links}. <a href="/cunha.adv/areas-de-atuacao/{a["area"]}.html">Conheça a atuação do escritório</a>.</p>
            </div>
            <p class="nota-info">{S.NOTA} Informações conferidas em {ATUALIZADO}; a legislação pode mudar.</p>
{S.contato()}        </div></section>
'''
    return com_blogcss(S.head(a["titulo"], a["resumo"])) + corpo + S.FOOT

def pagina(caminho, titulo, desc, intro, lista, filtro=False):
    barra = ""
    if filtro:
        opts = "".join(f'<option value="{k}">{E(v)}</option>' for k, v in ASSUNTOS.items() if any(pertence(i, k) for i in lista))
        barra = ('            <div class="busca" data-filtro><input type="search" placeholder="Buscar por palavra" aria-label="Buscar"> '
                 f'<select aria-label="Filtrar por assunto"><option value="">Todos os assuntos</option>{opts}</select></div>\n')
    corpo = f'''        <section class="pagina-area"><div class="container container-largo">
            <p class="voltar"><a href="/cunha.adv/blog/index.html">&larr; Blog</a></p>
            <h1>{E(titulo)}</h1>
            <p class="intro-area">{intro}</p>
{barra}            <div class="article-list">
{"".join(card(i) for i in lista)}            </div>
            <p id="sem-resultados" class="nota-info" hidden>Nenhum resultado para essa busca.</p>
{S.contato()}        </div></section>
'''
    escrever(caminho, com_blogcss(S.head(titulo, desc)) + corpo + S.FOOT)

def trocar(texto, marca, conteudo):
    return re.sub(rf"(<!--{marca}-->).*?(<!--/{marca}-->)", lambda m: m.group(1) + "\n" + conteudo + m.group(2), texto, flags=re.S)

def cards_home():
    out = ""
    for fr, cor, img, t, tx, pos in S.HOME_CARDS:
        out += f'''                    <div class="card card-{cor}">
                        <a href="/cunha.adv/areas-de-atuacao/index.html#{fr}" class="card-imagem" tabindex="-1" aria-hidden="true"><img src="/cunha.adv/img/{quote(img)}" alt="" class="card-image" loading="lazy" style="object-position: {pos}"></a>
                        <div class="card-content">
                            <h3 class="card-title">{E(t)}</h3>
                            <p class="card-text">{E(tx)}</p>
                            <a href="/cunha.adv/areas-de-atuacao/index.html#{fr}" class="card-link">Ver áreas <i class="fas fa-arrow-right card-link-icon"></i></a>
                        </div>
                    </div>
'''
    return out

def verificacoes_home():
    v = S.VERIFICACOES
    itens = "".join(f'''                    <article class="verificacao">
                        <i class="fas {ic}" aria-hidden="true"></i>
                        <h3>{E(t)}</h3>
                        <p>{E(tx)}</p>
                        <p class="verificacao-entrega"><strong>O que o cliente recebe:</strong> {E(en)}</p>
                    </article>
''' for ic, t, tx, en in v["itens"])
    return f'''        <section class="verificacoes" id="verificacoes">
            <div class="verificacoes-container">
                <div class="verificacoes-header">
                    <h2 class="verificacoes-titulo">{E(v["titulo"])}</h2>
                    <p class="verificacoes-sub">{E(v["subtitulo"])}</p>
                </div>
                <div class="verificacoes-grid">
{itens}                </div>
                <div class="verificacoes-rodape">
                    <p>{E(v["rodape"])}</p>
                    <p><a href="/cunha.adv/areas-de-atuacao/index.html" class="btn btn-outline">Conheça as áreas de atuação</a></p>
                </div>
            </div>
        </section>
'''

def atualizar_nav():
    """Recria o menu do cabeçalho e a coluna 'Navegação' do rodapé a partir de S.NAV."""
    nav = "".join(f'''                <li class="nav-item">
                    <a href="/cunha.adv/{arq}" class="nav-link" data-page-name="{chave}">
                        <span class="link-text">{E(txt)}</span>
                    </a>
                </li>
''' for arq, txt, chave in S.NAV)
    p = f"{ROOT}/includes/header.html"
    h = re.sub(r'(<ul class="nav-list" id="nav-list">\n).*?(            </ul>)', lambda m: m.group(1) + nav + m.group(2), open(p, encoding="utf-8").read(), flags=re.S)
    escrever(p, h)
    rod = "".join(f'                    <li><a href="/cunha.adv/{arq}" class="footer-link"><i class="fas fa-chevron-right link-icon"></i>{E(txt)}</a></li>\n'
                  for arq, txt, chave in S.NAV if chave != "areas-de-atuacao")
    p = f"{ROOT}/includes/footer.html"
    f = re.sub(r'(Navegação</h3>\s*<ul class="footer-links">\n).*?(                </ul>)', lambda m: m.group(1) + rod + m.group(2), open(p, encoding="utf-8").read(), flags=re.S)
    escrever(p, f)

def embutir_includes():
    """Coloca header e footer direto no HTML (visíveis a buscadores e sem depender de JavaScript)."""
    inc = {m: open(f"{ROOT}/includes/{n}.html", encoding="utf-8").read() for m, n in (("HEADER", "header"), ("FOOTER", "footer"))}
    for p in glob.glob(f"{ROOT}/**/*.html", recursive=True):
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        if rel.startswith(("includes/", "build/")):
            continue
        s = open(p, encoding="utf-8").read()
        for marca in ("HEADER", "FOOTER"):
            div = f'<div id="{marca.lower()}-placeholder">'
            s = s.replace(div + "</div>", f"{div}<!--{marca}--><!--/{marca}--></div>")
            s = trocar(s, marca, inc[marca])
        escrever(p, s)

def sitemap():
    urls = []
    for p in sorted(glob.glob(f"{ROOT}/**/*.html", recursive=True)):
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        if rel.startswith(("includes/", "build/")) or "template" in rel:
            continue
        urls.append(rel)
    hoje = datetime.date.today().isoformat()
    escrever(f"{ROOT}/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
             + "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{hoje}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    return len(urls)

def main():
    S.main()
    antigo = f"{ROOT}/entregas-e-solucoes.html"
    if os.path.exists(antigo):
        os.remove(antigo)
    atualizar_nav()
    pagina_inicial = f"{ROOT}/index.html"
    inicio = trocar(open(pagina_inicial, encoding="utf-8").read(), "CARDS", cards_home())
    escrever(pagina_inicial, trocar(inicio, "VERIFICACOES", verificacoes_home()))
    todos = itens()
    for a in ARTIGOS:
        escrever(f"{ROOT}/blog/{a['slug']}.html", artigo_html(a))
    # "Aprenda mais" nas páginas de área
    for _, slug, *_ in S.AREAS:
        rel = [a for a in ARTIGOS if a["area"] == slug]
        if rel:
            p = f"{ROOT}/areas-de-atuacao/{slug}.html"
            bloco = ('<section class="relacionados"><h2>Aprenda mais</h2><ul>' + "".join(
                f'<li><a href="/cunha.adv/blog/{a["slug"]}.html">{E(a["titulo"])}</a></li>' for a in rel) + '</ul></section>\n            ')
            escrever(p, open(p, encoding="utf-8").read().replace('<p class="nota-info">', bloco + '<p class="nota-info">', 1))
    # páginas do blog
    pagina(f"{ROOT}/blog/artigos.html", "Todos os artigos", "Todos os artigos do blog, com busca e filtro por assunto.",
           "Use a busca ou escolha um assunto.", [i for i in todos if i["tipo"] == "artigo"], filtro=True)
    ativos = [k for k in ASSUNTOS if any(pertence(i, k) for i in todos)]
    for k in ativos:
        link = k if k in AREA_NOME else "tributario"
        pagina(f"{ROOT}/blog/assunto/{k}.html", ASSUNTOS[k], f"Conteúdo sobre {ASSUNTOS[k]}.",
               f'Conteúdo sobre {E(ASSUNTOS[k])}. <a href="/cunha.adv/areas-de-atuacao/{link}.html">Conheça a atuação do escritório</a>.',
               [i for i in todos if pertence(i, k)])
    for tipo, arq, tit in (("video", "videos.html", "Vídeos"), ("ebook", "guias.html", "Guias e e-books")):
        lista = [i for i in todos if i["tipo"] == tipo]
        if lista:
            pagina(f"{ROOT}/blog/{arq}", tit, f"{tit} do blog.", "Conteúdo em formato de " + tit.lower() + ".", lista)
        elif os.path.exists(f"{ROOT}/blog/{arq}"):
            os.remove(f"{ROOT}/blog/{arq}")
    # índice do blog
    idx = f"{ROOT}/blog/index.html"
    s = open(idx, encoding="utf-8").read()
    chips = '<a class="chip" href="/cunha.adv/blog/artigos.html">Todos</a>' + "".join(
        f'<a class="chip" href="/cunha.adv/blog/assunto/{k}.html">{E(ASSUNTOS[k])}</a>' for k in ativos)
    s = trocar(s, "ASSUNTOS", chips)
    marcados = [x for x in todos if x.get("destaque")][:3]
    destaque = (f'<h2 class="blog-subtitulo">Em destaque</h2>\n                <div class="article-list destaques">\n'
                + "".join(card(i) for i in marcados) + "                </div>\n") if len([i for i in todos if i["tipo"] == "artigo"]) >= 9 and marcados else ""
    s = trocar(s, "DESTAQUES", destaque)
    s = trocar(s, "ARTIGOS", "".join(slide(i) for i in todos if i["tipo"] == "artigo"))
    escrever(idx, s)
    embutir_includes()
    n = sitemap()
    print(f"Itens: {len(todos)} | assuntos ativos: {len(ativos)} | sitemap: {n} URLs")

if __name__ == "__main__":
    main()
