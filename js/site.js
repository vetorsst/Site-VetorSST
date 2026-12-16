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
const alvo = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
if (alvo && alvo.tagName === 'DETAILS') alvo.open = true;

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
