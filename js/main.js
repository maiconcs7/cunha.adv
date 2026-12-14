/**
 * CUNHA SOLUÇÕES JURÍDICAS — Script Principal
 * Substitui: header.js, footer.js, script.js, hamburger.js, loadComponents.js
 *
 * Uso em todas as páginas:
 *   <script src="/cunha.adv/js/main.js" defer></script>
 */

/* ============================================================
   CARREGAMENTO DE COMPONENTES (header + footer)
   ============================================================ */
function loadComponent(targetId, path) {
    const el = document.getElementById(targetId);
    if (!el) return;
    if (el.children.length) {
        document.dispatchEvent(new CustomEvent('componentLoaded', { detail: { id: targetId, path } }));
        return;
    }

    fetch(path)
        .then(r => {
            if (!r.ok) throw new Error(`HTTP ${r.status}`);
            return r.text();
        })
        .then(html => {
            el.innerHTML = html;

            /* Re-executar scripts embutidos no componente */
            el.querySelectorAll('script').forEach(s => {
                const ns = document.createElement('script');
                [...s.attributes].forEach(a => ns.setAttribute(a.name, a.value));
                ns.textContent = s.textContent;
                s.replaceWith(ns);
            });

            document.dispatchEvent(new CustomEvent('componentLoaded', {
                detail: { id: targetId, path }
            }));
        })
        .catch(err => {
            console.warn(`Componente não carregado (${path}):`, err);
        });
}

/* ============================================================
   HEADER: scroll-shadow + link ativo
   ============================================================ */
function initHeader() {
    const header = document.querySelector('.site-header');
    if (!header) return;

    /* Scroll shadow */
    window.addEventListener('scroll', () => {
        header.classList.toggle('header-scrolled', window.scrollY > 40);
    }, { passive: true });

    /* Link ativo */
    const path = window.location.pathname;
    document.querySelectorAll('.nav-link[data-page-name]').forEach(link => {
        const page = link.getAttribute('data-page-name');
        const ativo = page === 'index.html' ? /\/cunha\.adv\/(index\.html)?$/.test(path) : path.includes(page);
        if (page && ativo) link.classList.add('active');
    });
}

/* ============================================================
   HAMBURGER
   ============================================================ */
function initHamburger() {
    const toggle  = document.querySelector('.menu-toggle');
    const navList = document.querySelector('.nav-list');
    const overlay = document.querySelector('.nav-overlay');
    if (!toggle || !navList) return;

    function close() {
        toggle.setAttribute('aria-expanded', 'false');
        navList.classList.remove('active');
        overlay && overlay.classList.remove('active');
        document.body.style.overflow = '';
    }

    function open() {
        toggle.setAttribute('aria-expanded', 'true');
        navList.classList.add('active');
        overlay && overlay.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    toggle.addEventListener('click', () => {
        toggle.getAttribute('aria-expanded') === 'true' ? close() : open();
    });

    overlay && overlay.addEventListener('click', close);
    navList.querySelectorAll('.nav-link').forEach(l => l.addEventListener('click', close));

    /* Fechar com ESC */
    document.addEventListener('keydown', e => {
        if (e.key === 'Escape') close();
    });
}

/* ============================================================
   FOOTER: ano dinâmico
   ============================================================ */
function initCookies() {
    try { if (localStorage.getItem('cookies-ok')) return; } catch (e) {}
    const b = document.createElement('div');
    b.className = 'cookie-banner';
    b.innerHTML = '<p>Usamos cookies para melhorar a navegação. Veja a <a href="/cunha.adv/politica-de-privacidade.html">Política de Privacidade</a>.</p><button class="btn btn-primary" type="button">Aceitar</button>';
    b.querySelector('button').addEventListener('click', () => {
        try { localStorage.setItem('cookies-ok', '1'); } catch (e) {}
        b.remove();
    });
    document.body.appendChild(b);
}

function initCarrossel() {
    document.querySelectorAll('.carrossel').forEach(c => {
        const track = c.querySelector('.carrossel-track');
        if (!track || !track.children.length) return;
        const itens = track.children;
        const prev = c.querySelector('.prev'), next = c.querySelector('.next');
        const dots = c.parentElement.querySelector('.carrossel-dots');
        let alvos = [0];

        const atual = () => {
            let melhor = 0, menor = Infinity;
            alvos.forEach((a, i) => {
                const d = Math.abs(track.scrollLeft - a);
                if (d < menor) { menor = d; melhor = i; }
            });
            return melhor;
        };
        const ir = i => track.scrollTo({ left: alvos[Math.max(0, Math.min(i, alvos.length - 1))], behavior: 'smooth' });
        const marcar = () => {
            const i = atual();
            if (dots) [...dots.children].forEach((d, k) => d.classList.toggle('ativo', k === i));
            const ct = dots && dots.querySelector('.carrossel-contador');
            if (ct) ct.textContent = (i + 1) + ' / ' + alvos.length;
            if (prev) prev.disabled = i <= 0;
            if (next) next.disabled = i >= alvos.length - 1;
        };
        const calcular = () => {
            const passo = itens.length > 1 ? itens[1].offsetLeft - itens[0].offsetLeft : track.clientWidth;
            const porPagina = Math.max(1, Math.round(track.clientWidth / passo));
            const maximo = track.scrollWidth - track.clientWidth;
            const paginas = Math.ceil(itens.length / porPagina);
            alvos = Array.from({ length: paginas }, (_, i) => Math.min(i * porPagina * passo, maximo));
            c.classList.toggle('sem-paginas', paginas <= 1);
            if (dots) {
                dots.innerHTML = '';
                if (paginas > 7) {
                    const ct = document.createElement('span');
                    ct.className = 'carrossel-contador';
                    dots.appendChild(ct);
                } else if (paginas > 1) alvos.forEach((_, i) => {
                    const d = document.createElement('button');
                    d.type = 'button';
                    d.setAttribute('aria-label', 'Página ' + (i + 1) + ' de ' + paginas);
                    d.addEventListener('click', () => ir(i));
                    dots.appendChild(d);
                });
            }
            marcar();
        };

        prev && prev.addEventListener('click', () => ir(atual() - 1));
        next && next.addEventListener('click', () => ir(atual() + 1));
        track.addEventListener('scroll', () => window.requestAnimationFrame(marcar), { passive: true });
        window.addEventListener('resize', calcular);
        calcular();
    });
}

function initFiltro() {
    const f = document.querySelector('[data-filtro]');
    if (!f) return;
    const busca = f.querySelector('input'), sel = f.querySelector('select');
    const cards = document.querySelectorAll('[data-busca]');
    const vazio = document.getElementById('sem-resultados');
    const norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    const aplicar = () => {
        const q = norm(busca.value.trim()), a = sel.value;
        // singular/plural: "licitação" também encontra "licitações"
        const vs = [q];
        if (q.endsWith('ao')) vs.push(q.slice(0, -2) + 'oes');
        if (q.endsWith('oes')) vs.push(q.slice(0, -3) + 'ao');
        if (q.length > 3) vs.push(q.endsWith('s') ? q.slice(0, -1) : q + 's');
        let n = 0;
        cards.forEach(c => {
            const texto = norm(c.dataset.busca);
            const ok = (!a || c.dataset.assunto.split(' ').includes(a)) && (!q || vs.some(x => texto.includes(x)));
            c.hidden = !ok;
            if (ok) n++;
        });
        if (vazio) vazio.hidden = n > 0;
    };
    busca.addEventListener('input', aplicar);
    sel.addEventListener('change', aplicar);
}

function initFooter() {
    const yr = document.getElementById('current-year');
    if (yr) yr.textContent = new Date().getFullYear();
}

/* ============================================================
   WHATSAPP FLUTUANTE: aparece após 300px de scroll
   ============================================================ */
function initWhatsApp() {
    const btn = document.querySelector('.whatsapp-float');
    if (!btn) return;

    /* Começa invisível */
    btn.style.opacity = '0';
    btn.style.pointerEvents = 'none';
    btn.style.transition = 'opacity 0.3s ease';

    window.addEventListener('scroll', () => {
        const show = window.scrollY > 300;
        btn.style.opacity       = show ? '1' : '0';
        btn.style.pointerEvents = show ? 'auto' : 'none';
    }, { passive: true });
}

/* ============================================================
   SCROLL SUAVE PARA ÂNCORAS
   ============================================================ */
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(a => {
        a.addEventListener('click', e => {
            const id = a.getAttribute('href');
            if (id === '#') return;
            const target = document.querySelector(id);
            if (!target) return;
            e.preventDefault();
            window.scrollTo({
                top: target.getBoundingClientRect().top + window.scrollY
                     - (parseInt(getComputedStyle(document.documentElement)
                        .getPropertyValue('--header-height')) || 80),
                behavior: 'smooth'
            });
        });
    });
}

/* ============================================================
   INICIALIZAÇÃO
   ============================================================ */
document.addEventListener('DOMContentLoaded', () => {
    /* Carregar header e footer nos placeholders */

    /* Quando o header carregar, inicializar comportamentos */
    document.addEventListener('componentLoaded', e => {
        if (e.detail.id === 'header-placeholder') {
            initHeader();
            initHamburger();
        }
        if (e.detail.id === 'footer-placeholder') {
            initFooter();
        }
    });

    loadComponent('header-placeholder', '/cunha.adv/includes/header.html');
    loadComponent('footer-placeholder', '/cunha.adv/includes/footer.html');
    initSmoothScroll();
    initCookies();
    initCarrossel();
    initFiltro();
});
