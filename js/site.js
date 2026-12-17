// Vetor SST · comportamento comum a todas as páginas
document.documentElement.classList.add('js');

// Menu no celular
const topo = document.getElementById('topo');
const botao = topo && topo.querySelector('.abre-menu');
if (botao) {
  botao.addEventListener('click', () => {
    const aberto = topo.classList.toggle('aberto');
    botao.setAttribute('aria-expanded', aberto);
    botao.setAttribute('aria-label', aberto ? 'Fechar menu' : 'Abrir menu');
    document.body.style.overflow = aberto ? 'hidden' : '';
  });
}

// Entrada suave ao rolar
const io = new IntersectionObserver(entradas => {
  entradas.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } });
}, { rootMargin: '0px 0px -6% 0px' });
document.querySelectorAll('.surge').forEach(el => io.observe(el));

// Link direto para uma pergunta (ex.: vepro.html#acesso) já abre a resposta
function abrePergunta() {
  const alvo = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (alvo && alvo.tagName === 'DETAILS') {
    alvo.open = true;
    alvo.closest('.surge')?.classList.add('visto');
  }
}
abrePergunta();
window.addEventListener('hashchange', abrePergunta);

// Busca de siglas
const busca = document.getElementById('busca-sigla');
if (busca) {
  const verbetes = [...document.querySelectorAll('.verbete')];
  const vazio = document.getElementById('sem-resultado');
  const norm = t => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  busca.addEventListener('input', () => {
    const q = norm(busca.value.trim());
    let n = 0;
    verbetes.forEach(v => {
      const ok = !q || norm(v.dataset.busca).includes(q);
      v.hidden = !ok;
      if (ok) { n++; v.classList.add('visto'); }
    });
    vazio.hidden = n > 0;
  });
}

// Formulário de contato: ainda sem envio real. [CONFIRMAR destino]
const form = document.getElementById('form-contato');
if (form) {
  // Vindo de outra página com ?assunto=carreiras, o assunto já chega escolhido
  const chave = new URLSearchParams(location.search).get('assunto');
  const opcao = chave && form.querySelector(`option[data-chave="${CSS.escape(chave)}"]`);
  if (opcao) opcao.selected = true;

  form.addEventListener('submit', ev => {
    ev.preventDefault();
    if (!form.reportValidity()) return;
    form.classList.add('enviado');
    form.querySelector('button').disabled = true;
  });
}

// Avaliações do Google (página inicial). Configuração e regras de uso no README.md.
const caixaAval = document.querySelector('.avaliacoes[data-chave][data-lugar]');
if (caixaAval) {
  const falha = () => { caixaAval.closest('.prova-home')?.setAttribute('hidden', ''); };
  const el = (tag, cls, texto) => { const e = document.createElement(tag); if (cls) e.className = cls; if (texto != null) e.textContent = texto; return e; };
  const estrelas = n => '★★★★★☆☆☆☆☆'.slice(5 - Math.round(n), 10 - Math.round(n));

  window.vetorAvaliacoes = async () => {
    try {
      const { Place } = await google.maps.importLibrary('places');
      const lugar = new Place({ id: caixaAval.dataset.lugar, requestedLanguage: 'pt-BR' });
      await lugar.fetchFields({ fields: ['rating', 'userRatingCount', 'reviews', 'googleMapsURI'] });
      const lista = (lugar.reviews || []).filter(r => r.text).slice(0, 3);
      if (!lugar.rating || !lista.length) return falha();

      caixaAval.replaceChildren();
      const resumo = el('div', 'aval-resumo');
      resumo.append(el('strong', null, lugar.rating.toFixed(1).replace('.', ',')),
        el('span', 'aval-estrelas', estrelas(lugar.rating)),
        el('span', 'aval-total', `${lugar.userRatingCount} avaliações no Google`));
      const ul = el('ul', 'aval-lista');
      lista.forEach(r => {
        const li = el('li');
        const autor = el('p', 'aval-autor', r.authorAttribution?.displayName || 'Cliente');
        autor.append(el('span', null, ` · ${estrelas(r.rating)} · ${r.relativePublishTimeDescription || ''}`));
        li.append(autor, el('p', null, r.text));
        ul.append(li);
      });
      const rodape = el('div', 'aval-rodape');
      rodape.append(el('span', null, 'Avaliações do Google'));
      if (lugar.googleMapsURI) {
        const a = el('a', 'link-seta', 'Ver todas no Google Maps');
        a.href = lugar.googleMapsURI; a.target = '_blank'; a.rel = 'noopener';
        rodape.append(a);
      }
      caixaAval.append(resumo, ul, rodape);
    } catch (e) { falha(); }
  };
  window.gm_authFailure = falha;
  const s = document.createElement('script');
  s.src = `https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(caixaAval.dataset.chave)}&v=weekly&loading=async&language=pt-BR&callback=vetorAvaliacoes`;
  s.async = true; s.onerror = falha;
  document.head.append(s);
}

// Notícias: filtro por assunto (página Conteúdo)
const filtrosNoticia = document.querySelector('.noticias-filtros');
if (filtrosNoticia) {
  filtrosNoticia.addEventListener('click', ev => {
    const b = ev.target.closest('button[data-filtro]');
    if (!b) return;
    filtrosNoticia.querySelectorAll('button').forEach(x => { const on = x === b; x.classList.toggle('ativo', on); x.setAttribute('aria-pressed', on); });
    document.querySelectorAll('.noticias-lista .noticia').forEach(li => {
      li.hidden = b.dataset.filtro !== 'todas' && li.dataset.categoria !== b.dataset.filtro;
    });
  });
}
