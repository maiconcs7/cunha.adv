#!/usr/bin/env python3
"""Gera o site inteiro (áreas, entregas, artigos do blog e lista do blog).
Uso, na raiz do repositório:  python3 build/gerar_site.py
Dados: build/build.py (áreas e serviços) e build/artigos.py (artigos)."""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as S
from artigos import ARTIGOS, LEGADOS

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
E = html.escape
ATUALIZADO = "dezembro de 2026"
AREA_NOME = {a[1]: a[2] for a in S.AREAS}

def lista(itens, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{E(i)}</li>" for i in itens) + f"</{tag}>"

def artigo_html(a):
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in a["faq"])
    corpo = f'''        <section class="pagina-area"><div class="container">
            <p class="voltar"><a href="/cunha.adv/blog/index.html">&larr; Blog</a></p>
            <span class="category-tag">{E(a["cat"])}</span>
            <h1>{E(a["titulo"])}</h1>
            <p class="meta-artigo">Atualizado em {ATUALIZADO}</p>
            <div class="em-resumo"><p class="em-resumo-titulo">Em resumo</p><p>{E(a["resumo"])}</p></div>
            <div class="conteudo-area">
                <h2>O que é</h2><p>{E(a["oque"])}</p>
                <h2>Como funciona na prática</h2>{lista(a["passos"], "ol")}
                <h2>Um exemplo simples</h2><p>{E(a["exemplo"])}</p>
                <h2>Como o advogado atua</h2>
                <div class="como-atua"><div class="como-atua-cols">
                    <div><h4>Na via judicial</h4><p>{E(a["judicial"])}</p></div>
                    <div><h4>Na negociação</h4><p>{E(a["negociacao"])}</p></div>
                </div></div>
                <h2>Erros comuns</h2>{lista(a["erros"])}
                <h2>Perguntas frequentes</h2>{faq}
                <p>Área relacionada: <a href="/cunha.adv/areas-de-atuacao/{a["area"]}.html">{E(AREA_NOME[a["area"]])}</a></p>
            </div>
            <p class="nota-info">{S.NOTA} Informações conferidas em {ATUALIZADO}; a legislação pode mudar.</p>
{S.contato()}        </div></section>
'''
    topo = S.head(a["titulo"], a["resumo"]).replace(
        'href="/cunha.adv/css/style.css">', 'href="/cunha.adv/css/style.css">\n    <link rel="stylesheet" href="/cunha.adv/css/blog.css">', 1)
    return topo + corpo + S.FOOT

def card(slug, cat, titulo, resumo, img=None):
    imagem = (f'<a href="/cunha.adv/blog/{slug}.html" class="article-image-link"><img src="/cunha.adv/img/blog_destaques/{img}" '
              f'alt="" class="article-image" loading="lazy"></a>') if img else ""
    return (f'                    <article class="article-card">{imagem}<div class="article-content">'
            f'<span class="category-tag">{E(cat)}</span>'
            f'<h2 class="article-title"><a href="/cunha.adv/blog/{slug}.html">{E(titulo)}</a></h2>'
            f'<p class="article-summary">{E(resumo)}</p>'
            f'<div class="article-meta"><a href="/cunha.adv/blog/{slug}.html" class="read-more-link">Ler artigo <i class="fas fa-arrow-right"></i></a></div>'
            f'</div></article>\n')

def escrever(caminho, conteudo):
    open(caminho, "w", encoding="utf-8").write(conteudo)

def main():
    S.main()
    os.makedirs(f"{ROOT}/blog", exist_ok=True)
    for a in ARTIGOS:
        escrever(f"{ROOT}/blog/{a['slug']}.html", artigo_html(a))
    # "Aprenda mais" nas páginas de área
    for _, slug, *_ in S.AREAS:
        rel = [a for a in ARTIGOS if a["area"] == slug]
        if not rel:
            continue
        p = f"{ROOT}/areas-de-atuacao/{slug}.html"
        s = open(p, encoding="utf-8").read()
        bloco = ('<section class="relacionados"><h2>Aprenda mais</h2><ul>' + "".join(
            f'<li><a href="/cunha.adv/blog/{a["slug"]}.html">{E(a["titulo"])}</a></li>' for a in rel) + '</ul></section>\n            ')
        escrever(p, s.replace('<p class="nota-info">', bloco + '<p class="nota-info">', 1))
    # lista do blog (entre marcadores)
    # mais recentes primeiro (novos artigos entram no fim de ARTIGOS)
    todos = [(a["slug"], a["cat"], a["titulo"], a["resumo"], a.get("img")) for a in reversed(ARTIGOS)]
    todos += [l for l in LEGADOS if os.path.exists(f"{ROOT}/blog/{l[0]}.html")]
    cards = "".join('                    <div class="carrossel-item">\n' + card(*t) + '                    </div>\n' for t in todos)
    idx = f"{ROOT}/blog/index.html"
    s = open(idx, encoding="utf-8").read()
    s = re.sub(r"(<!--ARTIGOS-->).*?(<!--/ARTIGOS-->)", lambda m: m.group(1) + "\n" + cards + "                    " + m.group(2), s, flags=re.S)
    escrever(idx, s)
    print("Artigos:", len(ARTIGOS))

if __name__ == "__main__":
    main()
