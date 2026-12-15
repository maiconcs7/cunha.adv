# Cunha Soluções Jurídicas — como manter o site
- Áreas, serviços e "Entregas e soluções": edite `build/build.py`.
- Artigos, vídeos e e-books: edite `build/artigos.py` (campos opcionais: `tipo="video"` + `youtube="ID"`, `tipo="ebook"` + `arquivo`, `destaque=True`, `tags`, `data="AAAA-MM-DD"`).
- Depois rode, na raiz: `python3 build/gerar_site.py`, ou ative a publicação automática (veja `build/gerar-site.yml.exemplo`).
- Artigos antigos: copie os `.html` para `blog/`; eles voltam à lista automaticamente.
