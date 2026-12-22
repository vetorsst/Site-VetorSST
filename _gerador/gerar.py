# Gera as páginas HTML do site da Vetor SST.
# Uso (na pasta site):  python _gerador/gerar.py
# Cabeçalho e rodapé ficam aqui uma vez só; o conteúdo fica em conteudo.py.

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from conteudo import CATEGORIAS_NOTICIA, CONTATO, EDITORIAS, GOOGLE, GRUPOS, NOTICIAS, SERVICOS, SIGLAS  # noqa: E402

VALORES = [
    ("Responsabilidade extrema", "vetor-escudo"),
    ("Sinceridade em qualquer situação", "vetor-documento-aprovado"),
    ("Cliente em primeiro", "vetor-equipe"),
    ("Agilidade", "vetor-calendario"),
    ("Time", "vetor-coracao-batimento"),
    ("Paixão e energia", "vetor-crescimento"),
]

RAIZ = pathlib.Path(__file__).resolve().parent.parent
POR_SLUG = {s["slug"]: s for s in SERVICOS}

SETA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICO_WHATS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20.5l1.6-5.2A8.5 8.5 0 1 1 21 11.5Z"/></svg>'
ICO_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICO_LOCAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
ICO_HORA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'


# ---------------------------------------------------------------- moldura

def cabecalho(r, ativo):
    acesso = f'<a href="{CONTATO["vepro_acesso"]}" target="_blank" rel="noopener">Área do cliente Vepro</a>' if CONTATO["vepro_acesso"] else ""
    def cls(nome):
        return ' class="ativo" aria-current="page"' if ativo == nome else ""

    colunas = []
    for gid, gnome, _ in GRUPOS:
        itens = "".join(
            f'<li><a href="{r}servicos/{s["slug"]}.html"><b>{s["sigla"]}</b> {s["nome"]}</a></li>'
            for s in SERVICOS if s["grupo"] == gid
        )
        colunas.append(f'<div><p class="sub-titulo">{gnome}</p><ul>{itens}</ul></div>')

    return f"""<header class="topo" id="topo">
  <div class="wrap barra-principal">
    <a class="marca" href="{r}index.html" aria-label="Vetor SST, página inicial">
      <img src="{r}assets/logos/vetor-principal-negativa.svg" alt="Vetor SST" width="180" height="57">
    </a>
    <button class="abre-menu" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <nav class="menu" id="menu" aria-label="Principal">
      <a href="{r}sobre.html"{cls("sobre")}>Quem somos</a>
      <div class="tem-sub">
        <a href="{r}servicos.html"{cls("servicos")}>O que fazemos</a>
        <div class="sub">
          <div class="sub-grade">{"".join(colunas)}</div>
          <a class="sub-todos" href="{r}servicos.html">Ver todos os serviços {SETA}</a>
        </div>
      </div>
      <a href="{r}vepro.html"{cls("vepro")}>Vepro</a>
      <a href="{r}clientes.html"{cls("clientes")}>Clientes</a>
      <a href="{r}conteudo.html"{cls("conteudo")}>Conteúdo</a>
      <a href="{r}carreiras.html"{cls("carreiras")}>Carreiras</a>
      <a class="menu-cta{" ativo" if ativo == "contato" else ""}" href="{r}contato.html">Fale com a Vetor</a>
      {f'<div class="menu-util">{acesso}</div>' if acesso else ""}
    </nav>
  </div>
</header>"""


def rodape(r):
    serv = "".join(
        f'<li><a href="{r}servicos/{x["slug"]}.html">{"Treinamentos" if x["slug"] == "treinamentos" else ("Riscos psicossociais" if x["slug"] == "riscos-psicossociais" else x["sigla"])}</a></li>'
        for x in SERVICOS
    )
    return f"""<footer class="rodape">
  <div class="wrap">
    <div class="rodape-topo">
      <img class="logo" src="{r}assets/logos/vetor-horizontal-negativa.svg" alt="Vetor, Saúde e Segurança do Trabalho" width="240" height="46">
      <p class="frase">A direção certa em SST.</p>
    </div>
    <div class="grade">
      <div>
        <h2>Quem somos</h2>
        <ul>
          <li><a href="{r}sobre.html">A Vetor</a></li>
          <li><a href="{r}sobre.html#como-trabalhamos">Como trabalhamos</a></li>
          <li><a href="{r}clientes.html">Clientes</a></li>
          <li><a href="{r}carreiras.html">Carreiras</a></li>
        </ul>
      </div>
      <div>
        <h2>O que fazemos</h2>
        <ul class="duas-col">{serv}</ul>
      </div>
      <div>
        <h2>Conteúdo</h2>
        <ul>
          <li><a href="{r}conteudo.html">Todos os conteúdos</a></li>
          <li><a href="{r}siglas.html">Siglas de SST</a></li>
          <li><a href="{r}vepro.html">Vepro</a></li>
        </ul>
      </div>
      <div>
        <h2>Contato</h2>
        <ul>
          <li><a href="{CONTATO["whatsapp_link"]}">{CONTATO["whatsapp"]}</a></li>
          <li><a href="{CONTATO["email_link"]}">{CONTATO["email"]}</a></li>
          <li>{CONTATO["endereco"]}</li>
          <li class="redes"><a href="{CONTATO["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a><a href="{CONTATO["instagram"]}" target="_blank" rel="noopener">Instagram</a></li>
        </ul>
      </div>
    </div>
    <div class="base">
      <span>© 2026 Vetor SST · CNPJ {CONTATO["cnpj"]}</span>
      <nav aria-label="Informações legais"><a href="{r}privacidade.html">Política de privacidade</a><a href="{r}termos.html">Termos de uso</a></nav>
    </div>
  </div>
</footer>"""


def pagina(arquivo, titulo, descricao, ativo, corpo, classe_body=""):
    profundidade = arquivo.count("/")
    r = "../" * profundidade
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titulo}</title>
  <meta name="description" content="{descricao}">
  <meta name="theme-color" content="#012E45">
  <link rel="icon" href="{r}assets/logos/icone-vetor.svg" type="image/svg+xml">
  <link rel="preload" href="{r}assets/fontes/LibreFranklin-SemiBold.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="stylesheet" href="{r}css/site.css">
  <script>document.documentElement.classList.add("js")</script>
</head>
<body{f' class="{classe_body}"' if classe_body else ""}>
<!-- Página gerada por _gerador/gerar.py. Edite o conteúdo em _gerador/conteudo.py e gere de novo. -->
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
{cabecalho(r, ativo)}
<main id="conteudo">
{corpo.replace("{r}", r)}
</main>
{rodape(r)}
<script src="{r}js/site.js"></script>
</body>
</html>
'''
    destino = RAIZ / arquivo
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")
    print("gerado", arquivo)


def topo_interno(trilha, rotulo, titulo, lead, variante=""):
    partes = ['<a href="{r}index.html">Início</a>']
    for nome, href in trilha:
        partes.append('<span aria-hidden="true">/</span>')
        partes.append(f'<a href="{href}">{nome}</a>' if href else f'<span aria-current="page">{nome}</span>')
    migalhas = "".join(partes)
    return f'''<section class="topo-pagina {variante}">
  <div class="wrap">
    <nav class="migalhas" aria-label="Você está em">{migalhas}</nav>
    <h1>{titulo}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''


def cartao_servico(s, r="{r}"):
    return f'''<a class="cartao-servico surge" href="{r}servicos/{s["slug"]}.html">
  <img src="{r}assets/icones/{s["icone"]}.svg" alt="" aria-hidden="true">
  <span class="sigla">{s["sigla"]}</span>
  <h3>{s["titulo"]}</h3>
  <p>{s["definicao"]}</p>
  <span class="mais">Entenda {SETA}</span>
</a>'''


# ---------------------------------------------------------------- páginas

def inicio():
    grupos = ""
    for gid, gnome, gdesc in GRUPOS:
        links = "".join(
            f'<li><a href="{{r}}servicos/{s["slug"]}.html"><b>{s["sigla"]}</b><span>{s["nome"]}</span>{SETA}</a></li>'
            for s in SERVICOS if s["grupo"] == gid
        )
        grupos += f'<div class="grupo surge"><h3>{gnome}</h3><p>{gdesc}</p><ul>{links}</ul></div>'

    if GOOGLE["chave_api"] and GOOGLE["place_id"]:
        avaliacoes = (f'<div class="avaliacoes surge" data-chave="{GOOGLE["chave_api"]}" data-lugar="{GOOGLE["place_id"]}" aria-live="polite">'
                      '<p class="avaliacoes-carregando">Carregando avaliações do Google...</p></div>')
    else:
        avaliacoes = ('<div class="avaliacoes avaliacoes-pendente surge"><p>[CONECTAR: avaliações do Google pela API do Google Cloud. '
                      'Preencher GOOGLE em _gerador/conteudo.py; passo a passo no README.md.]</p></div>')

    corpo = f"""
<section class="abertura">
  <img class="cunha" src="{{r}}assets/elementos/vetor-cunha-pet.svg" alt="" aria-hidden="true">
  <div class="wrap abertura-grade">
    <img class="simbolo-abertura surge" src="{{r}}assets/logos/vetor-simbolo-ponta-gelo.svg" alt="" aria-hidden="true" width="460" height="427">
    <h1 class="surge">A direção certa em SST.</h1>
  </div>
</section>

<section class="intro">
  <div class="wrap intro-grade">
    <div>
      <h2 class="titulo surge">Equipe técnica e sistema próprio.</h2>
      <p class="lead surge">A Vetor SST é uma assessoria de Saúde e Segurança do Trabalho (SST) de Porto Alegre, com atendimento em todo o território brasileiro. Une equipe técnica e um sistema próprio, o Vepro, para acompanhar cada documento, exame e treinamento das empresas que atende.</p>
      <a class="link-seta surge" href="{{r}}sobre.html">Conheça a Vetor {SETA}</a>
    </div>
    <div>
      <figure class="intro-foto surge"><img src="{{r}}assets/fotos/equipe-douglas.jpg" alt="Integrante da equipe técnica da Vetor SST no escritório" width="900" height="1200" loading="lazy"></figure>
    </div>
  </div>
</section>

<section class="servicos-home">
  <div class="wrap">
    <div class="sec-cabeca">
      <div><h2 class="titulo surge">Documentos, exames e treinamentos em dia.</h2></div>
      <a class="link-seta surge" href="{{r}}servicos.html">Todos os serviços {SETA}</a>
    </div>
    <div class="grupos">{grupos}</div>
  </div>
</section>

<section class="vepro-faixa">
  <div class="wrap vepro-faixa-grade">
    <div>
      <img class="logo-vepro surge" src="{{r}}assets/logos/vepro-horizontal-positiva.svg" alt="Vepro, sistema de gestão de SST" width="200" height="45">
      <h2 class="dupla surge">O Vepro avisa. A Vetor resolve.</h2>
      <p class="lead surge">O Vepro é o sistema de gestão de SST da Vetor. Reúne os prazos de cada empresa num lugar só e avisa antes de vencer.</p>
      <a class="link-seta surge" href="{{r}}vepro.html">Conheça o Vepro {SETA}</a>
    </div>
    {tela_vepro()}
  </div>
</section>

<section class="prova-home">
  <div class="wrap prova-grade">
    <div>
      <h2 class="titulo surge">O que dizem os clientes da Vetor.</h2>
      <a class="link-seta surge" href="{{r}}clientes.html">Histórias de clientes {SETA}</a>
    </div>
    {avaliacoes}
  </div>
</section>

"""
    pagina("index.html", "Vetor SST · Saúde e Segurança do Trabalho",
           "A Vetor SST é uma assessoria de Saúde e Segurança do Trabalho de Porto Alegre. Equipe técnica e sistema próprio para manter documentos, exames e treinamentos em dia.",
           "inicio", corpo)


def lista_principios():
    itens = [
        "Nenhum prazo do cliente vence sem aviso.",
        "Sinceridade em qualquer situação, mesmo quando custa a venda.",
        "Sigla nunca fica sem explicação.",
        "Trabalhador e empresa do mesmo lado. Nunca um contra o outro.",
        "O que não está registrado no sistema não existe.",
    ]
    return '<ol class="principios surge">' + "".join(f"<li>{i}</li>" for i in itens) + "</ol>"


def tela_vepro():
    return '''<div class="tela surge" role="img" aria-label="Tela ilustrativa do Vepro com três prazos: PGR em dia, ASO periódico vencendo em 12 dias e treinamento resolvido.">
      <div class="tela-topo"><strong>Prazos da empresa</strong><span>Vepro da Vetor</span></div>
      <div class="item"><span class="doc">PGR</span><span class="det">Revisão programada</span><span class="estado em-dia">Em dia</span></div>
      <div class="item"><span class="doc">ASO periódico · 3 pessoas</span><span class="det">Setor de expedição</span><span class="estado vence">Vence em 12 dias</span></div>
      <div class="item"><span class="doc">Treinamento de NR</span><span class="det">Turma de reciclagem</span><span class="estado resolvido">Avisado · Resolvido</span></div>
      <p class="proximo">Vence em 12 dias. A Vetor já pode agendar o exame.</p>
      <p class="nota">Tela ilustrativa.</p>
    </div>'''


def sobre():
    corpo = topo_interno([("Quem somos", None)], "Quem somos",
                         "Assessoria de Saúde e Segurança do Trabalho.",
                         "Uma assessoria de Saúde e Segurança do Trabalho (SST) que trabalha antes: antes do vencimento, antes da fiscalização, antes do dano.") + f'''

<section class="texto-longo">
  <div class="wrap texto-grade">
    <div>
      <h2 class="titulo surge">De Porto Alegre, para empresas de qualquer porte.</h2>
    </div>
    <div class="prosa surge">
      <p>A Vetor SST é uma assessoria de Saúde e Segurança do Trabalho de Porto Alegre. Cuida dos programas, laudos, exames e treinamentos que as empresas precisam ter, e acompanha cada prazo num sistema próprio, o Vepro.</p>
      <p>Atende do escritório à fábrica, da empresa pequena à prefeitura, em todo o território brasileiro.</p>
    </div>
  </div>
</section>

<section class="metodo" id="como-trabalhamos">
  <div class="wrap">
    <h2 class="titulo surge">Mapeamos, sinalizamos e indicamos o próximo passo.</h2>
    <p class="lead surge">Toda empresa acumula prazos de Saúde e Segurança do Trabalho: programas, laudos, exames e treinamentos, cada um com a sua validade. Quando um deles vence sem providência, a empresa fica exposta a autuações e, principalmente, a riscos para quem trabalha. O método da Vetor existe para que isso não aconteça.</p>
    <div class="passos">
      <article class="passo surge"><img src="{{r}}assets/icones/vetor-checklist.svg" alt="" aria-hidden="true"><span class="num">01</span><h3>Mapeamos</h3><p>Realizamos visita técnica, entrevistamos os responsáveis pela rotina e levantamos as funções e os riscos de cada ambiente. A empresa passa a saber exatamente o que precisa ter e até quando.</p></article>
      <article class="passo surge"><img src="{{r}}assets/icones/vetor-calendario.svg" alt="" aria-hidden="true"><span class="num">02</span><h3>Sinalizamos</h3><p>Cada item é registrado no Vepro com a sua data de validade. Antes do vencimento, o sistema sinaliza a pendência à empresa e à equipe técnica da Vetor, com tempo para agir.</p></article>
      <article class="passo surge"><img src="{{r}}assets/icones/vetor-documento-aprovado.svg" alt="" aria-hidden="true"><span class="num">03</span><h3>Indicamos o próximo passo</h3><p>A equipe técnica define a providência e a conduz junto com a empresa: agenda exames, renova documentos e organiza treinamentos. A pendência é encerrada antes do prazo e fica registrada, pronta para apresentação à fiscalização ou à auditoria.</p></article>
    </div>
  </div>
</section>

<section class="time">
  <div class="wrap">
    <h2 class="titulo surge">Gente que conhece SST.</h2>
    <p class="lead surge">Técnicos e engenheiros de segurança do trabalho, médicos do trabalho e a equipe de atendimento. [CONFIRMAR: composição do time]</p>
    <div class="time-grade">
      <!-- [CONFIRMAR: fotos reais do time. O manual pede fotos reais, nunca banco de imagem.] -->
      <figure class="time-foto surge"><img src="{{r}}assets/fotos/time-yuri-obra.jpg" alt="Integrante da equipe técnica da Vetor SST em visita a uma obra" width="720" height="900" loading="lazy"></figure>
      <figure class="foto-vaga surge"><span>Foto do time</span></figure>
      <figure class="foto-vaga surge"><span>Foto do time</span></figure>
    </div>
  </div>
</section>

<section class="principios-home">
  <div class="wrap principios-grade">
    <div>
      <h2 class="titulo surge">O que a Vetor não negocia.</h2>
    </div>
    {lista_principios()}
  </div>
</section>

'''
    pagina("sobre.html", "Quem somos · Vetor SST",
           "Quem é a Vetor SST: assessoria de Saúde e Segurança do Trabalho de Porto Alegre. Propósito, missão, princípios, valores e como trabalhamos.",
           "sobre", corpo)


def servicos_hub():
    blocos = ""
    for gid, gnome, gdesc in GRUPOS:
        cartoes = "".join(cartao_servico(s) for s in SERVICOS if s["grupo"] == gid)
        blocos += f'''<section class="grupo-servicos" id="{gid}">
  <div class="wrap">
    <div class="grupo-cabeca"><h2 class="surge">{gnome}</h2><p class="surge">{gdesc}</p></div>
    <div class="cartoes">{cartoes}</div>
  </div>
</section>'''
    corpo = topo_interno([("O que fazemos", None)], "O que fazemos",
                         "Documentos, exames e treinamentos em dia.",
                         "O que a Vetor faz, explicado sigla por sigla. Cada empresa precisa de um conjunto diferente, conforme o número de empregados, a atividade e o grau de risco.") + f'''
{blocos}'''
    pagina("servicos.html", "O que fazemos · Vetor SST",
           "Serviços de Saúde e Segurança do Trabalho da Vetor SST: PGR, PCMSO, ASO, LTCAT, PPP, treinamentos de NR, CIPA, riscos psicossociais e eSocial.",
           "servicos", corpo)


def servico(s):
    grupo_nome = next(n for g, n, _ in GRUPOS if g == s["grupo"])
    entra = "".join(f"<li>{i}</li>" for i in s["entra"])
    rel = "".join(cartao_servico(POR_SLUG[x]) for x in s["relacionados"])
    corpo = topo_interno([("O que fazemos", "{r}servicos.html"), (s["sigla"], None)],
                         f'{grupo_nome} · {s["sigla"]}', s["titulo"], s["definicao"]) + f'''
<section class="servico-corpo">
  <div class="wrap servico-grade">
    <div class="servico-texto">
      <p class="cena surge">{s["cena"]}</p>

      <h2 class="surge">Quem precisa</h2>
      <p class="surge">{s["quem"]}</p>

      <h2 class="surge">Como a Vetor faz</h2>
      <ul class="lista-check surge">{entra}</ul>

      <p class="surge nota-vepro">Depois da entrega, os prazos ficam no Vepro, o sistema da Vetor, e o aviso chega antes de qualquer revisão ou renovação.</p>
    </div>
    <aside class="servico-lado surge">
      <div class="ficha">
        <img src="{{r}}assets/icones/{s["icone"]}.svg" alt="" aria-hidden="true">
        <p class="ficha-sigla">{s["sigla"]}</p>
        <p class="ficha-nome">{s["nome"]}</p>
        <dl>
          <dt>Base legal</dt><dd>{s["base"]}</dd>
          <dt>Grupo</dt><dd><a href="{{r}}servicos.html#{s["grupo"]}">{grupo_nome}</a></dd>
        </dl>
        <p class="ficha-nota">Texto informativo. A aplicação ao seu caso depende da atividade, do número de empregados e do grau de risco da empresa.</p>
      </div>
    </aside>
  </div>
</section>

<section class="relacionados">
  <div class="wrap">
    <h2 class="surge">Anda junto com</h2>
    <div class="cartoes">{rel}</div>
  </div>
</section>
'''
    pagina(f'servicos/{s["slug"]}.html', f'{s["sigla"]}: {s["nome"]} · Vetor SST',
           s["definicao"], "servicos", corpo)


def vepro():
    recursos = [
        ("vepro-notificacao", "Aviso antes do prazo", "Cada documento, exame e treinamento tem data. O Vepro avisa antes de vencer, com o próximo passo junto."),
        ("vepro-painel-dados", "Painel da empresa", "A situação de SST da empresa numa tela: o que está em dia, o que vence logo e o que já foi resolvido."),
        ("vepro-camadas", "Tudo num lugar só", "Programas, laudos, atestados e certificados guardados e fáceis de achar."),
    ]
    estados = [
        ("em-dia", "Em dia", "Tudo certo com este item."),
        ("vence", "Vence em [N] dias", "O aviso chega com o próximo passo: a Vetor já pode agendar."),
        ("vence", "Venceu, e agora?", "O que fazer hoje, explicado em passos."),
        ("resolvido", "Avisado · Resolvido", "O histórico de cada aviso e de cada solução."),
    ]
    corpo = f'''
<section class="topo-vepro">
  <img class="cunha" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='6 6 33.789 33.665'%3E%3Cpath fill='%23EC7455' d='M6,6c9.3,0,17.255,3.286,23.869,9.858c6.613,6.571,9.919,14.507,9.919,23.807V6H6z'/%3E%3C/svg%3E" alt="" aria-hidden="true">
  <div class="wrap">
    <nav class="migalhas" aria-label="Você está em"><a href="{{r}}index.html">Início</a><span aria-hidden="true">/</span><span aria-current="page">Vepro</span></nav>
    <img class="logo-vepro" src="{{r}}assets/logos/vepro-horizontal-positiva.svg" alt="Vepro, sistema de gestão de SST" width="300" height="68">
    <h1>O Vepro avisa. A Vetor resolve.</h1>
    <p class="lead">O Vepro é o sistema de gestão de Saúde e Segurança do Trabalho (SST) da Vetor. Não é uma empresa separada: é a parte da Vetor que não esquece nenhuma data.</p>
  </div>
</section>

<section class="vepro-sec">
  <div class="wrap vepro-faixa-grade">
    <div>
      <h2 class="titulo surge">Cada prazo com dia, aviso e próximo passo.</h2>
      <p class="lead surge">A equipe da Vetor cadastra os documentos, exames e treinamentos da empresa no Vepro. A partir daí, o sistema acompanha cada data e avisa antes. Quando o aviso chega, a equipe da Vetor já sabe o que fazer.</p>
    </div>
    {tela_vepro()}
  </div>
</section>

<section class="vepro-recursos">
  <div class="wrap">
    <h2 class="titulo surge">Menos planilha, mais tempo para o que importa.</h2>
    <div class="recursos-grade">{"".join(f'<article class="surge"><img src="{{r}}assets/icones/{ic}.svg" alt="" aria-hidden="true"><h3>{t}</h3><p>{d}</p></article>' for ic, t, d in recursos)}</div>
  </div>
</section>

<section class="vepro-perguntas">
  <div class="wrap perguntas-grade">
    <div><h2 class="titulo surge">Sobre o Vepro.</h2></div>
    <div class="faq surge">
      <details><summary>O Vepro é outra empresa?<i></i></summary><p>Não. O Vepro faz parte da Vetor. É o sistema que a equipe da Vetor usa para acompanhar os prazos de cada empresa atendida. Por isso a assinatura: Vepro da Vetor.</p></details>
      <details><summary>Quem cuida do que o Vepro avisa?<i></i></summary><p>A equipe técnica da Vetor. O Vepro avisa, a Vetor resolve, junto com a empresa.</p></details>
      <details id="acesso"><summary>Como a empresa acessa?<i></i></summary><p>O acesso ao Vepro é feito pelo endereço <a href="https://clientes.vetorsst.com.br" target="_blank" rel="noopener">clientes.vetorsst.com.br</a>, a partir de qualquer dispositivo com navegador de internet: computadores, notebooks, tablets e smartphones. Não é necessário instalar programa ou aplicativo.</p><p>Os usuários de cada empresa são cadastrados pela equipe da Vetor e recebem um convite por e-mail. A partir daí, o acesso é feito com e-mail e senha.</p></details>
    </div>
  </div>
</section>
'''
    pagina("vepro.html", "Vepro · Sistema de gestão de SST da Vetor",
           "O Vepro é o sistema de gestão de SST da Vetor. Acompanha os prazos de documentos, exames e treinamentos e avisa antes de vencer.",
           "vepro", corpo, "pagina-vepro")


def siglas():
    itens = ""
    for sg, nome, frase, slug in SIGLAS:
        ancora = sg.lower().replace("-", "")
        link = f'<a class="link-seta" href="{{r}}servicos/{slug}.html">Como a Vetor cuida disso {SETA}</a>' if slug else ""
        itens += f'''<article class="verbete surge" id="{ancora}" data-busca="{sg.lower()} {nome.lower()} {frase.lower()}">
  <h2>{sg}</h2>
  <div><p class="verbete-nome">{nome}</p><p>{frase}</p>{link}</div>
</article>'''
    corpo = topo_interno([("Conteúdo", "{r}conteudo.html"), ("Siglas", None)], "Sigla em 30 segundos",
                         "Sigla nunca fica sem explicação.",
                         "As siglas de Saúde e Segurança do Trabalho (SST) com a explicação que a Vetor usa no site, na proposta, no WhatsApp e no Vepro. Sempre com as mesmas palavras.") + f'''
<section class="glossario">
  <div class="wrap">
    <div class="busca surge">
      <label for="busca-sigla">Procurar sigla</label>
      <input id="busca-sigla" type="search" placeholder="Ex.: PGR, exame, acidente" autocomplete="off">
    </div>
    <div class="verbetes" id="verbetes">{itens}</div>
    <p class="sem-resultado" id="sem-resultado" hidden>Nenhuma sigla encontrada. Se faltar alguma, fale com a gente.</p>
  </div>
</section>
'''
    pagina("siglas.html", "Siglas de SST explicadas · Vetor SST",
           "PGR, PCMSO, LTCAT, ASO, CIPA, PPP e outras siglas de Saúde e Segurança do Trabalho explicadas em uma frase.",
           "conteudo", corpo)


def contato():
    corpo = topo_interno([("Contato", None)], "Contato",
                         "Fale com a Vetor.",
                         "Dúvidas, pedidos de clientes, imprensa ou parcerias. A equipe responde pelo canal que for melhor para você.") + f'''
<section class="contato-corpo">
  <div class="wrap contato-grade">
    <div class="canais surge">
      <a href="{CONTATO["whatsapp_link"]}">{ICO_WHATS}<span><b>WhatsApp</b>{CONTATO["whatsapp"]}</span></a>
      <a href="{CONTATO["email_link"]}">{ICO_MAIL}<span><b>E-mail</b>{CONTATO["email"]}</span></a>
      <div>{ICO_LOCAL}<span><b>Endereço</b>{CONTATO["endereco"]}</span></div>
      <div>{ICO_HORA}<span><b>Horário</b>{CONTATO["horario"]}</span></div>
      <p class="canais-nota">Atendemos empresas em todo o território brasileiro.</p>
    </div>

    <!-- [CONFIRMAR: para onde o formulário envia. Hoje só mostra a confirmação na tela.] -->
    <form class="form surge" id="form-contato" novalidate>
      <h2>Mande uma mensagem</h2>
      <div class="duas">
        <div class="campo"><label for="f-nome">Nome</label><input id="f-nome" name="nome" autocomplete="name" required></div>
        <div class="campo"><label for="f-empresa">Empresa</label><input id="f-empresa" name="empresa" autocomplete="organization"></div>
      </div>
      <div class="duas">
        <div class="campo"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div class="campo"><label for="f-tel">Telefone</label><input id="f-tel" name="telefone" type="tel" autocomplete="tel" inputmode="tel"></div>
      </div>
      <div class="campo">
        <label for="f-assunto">Assunto</label>
        <select id="f-assunto" name="assunto" required>
          <option value="">Escolha</option>
          <option value="Já sou cliente" data-chave="cliente">Já sou cliente</option>
          <option>Quero conhecer os serviços</option>
          <option>Vepro</option>
          <option value="Trabalhe na Vetor" data-chave="carreiras">Trabalhe na Vetor</option>
          <option value="Imprensa e parcerias" data-chave="imprensa">Imprensa e parcerias</option>
          <option>Outro assunto</option>
        </select>
      </div>
      <div class="campo"><label for="f-msg">Mensagem</label><textarea id="f-msg" name="mensagem" rows="5" required></textarea></div>
      <button class="btn btn-noite" type="submit">Enviar mensagem</button>
      <p class="aviso">Seus dados só servem para responder esta mensagem. Veja a <a href="{{r}}privacidade.html">Política de privacidade</a>.</p>
      <p class="ok" role="status">Mensagem recebida. A equipe da Vetor responde em breve.</p>
    </form>
  </div>
</section>
'''
    pagina("contato.html", "Contato · Vetor SST",
           "Fale com a Vetor SST, assessoria de Saúde e Segurança do Trabalho em Porto Alegre.",
           "contato", corpo)


def clientes():
    caso = """<article class="caso surge">
  <div class="caso-cabeca">
    <p class="caso-setor">[CONFIRMAR: setor e porte do cliente]</p>
    <h2>[CONFIRMAR: o caso em uma frase, com o cliente como protagonista]</h2>
  </div>
  <div class="caso-atos">
    <div><p class="ato-nome">A situação</p><p>[CONFIRMAR: como a empresa estava antes, em duas ou três frases. O que estava vencido, espalhado ou sem dono.]</p></div>
    <div><p class="ato-nome">O que a Vetor fez</p><p>[CONFIRMAR: os passos da Vetor, do mapeamento à rotina no Vepro.]</p></div>
    <div><p class="ato-nome">O resultado</p><p>[CONFIRMAR: o que mudou, com um número real quando houver.]</p></div>
  </div>
  <blockquote><p>[CONFIRMAR: frase do cliente, com autorização.]</p><footer>[CONFIRMAR: nome, cargo e empresa]</footer></blockquote>
</article>"""
    corpo = topo_interno([("Clientes", None)], "Clientes",
                         "Empresas em dia, contadas por elas.",
                         "Cada história aqui é real e foi contada com autorização.") + f"""
<section class="casos">
  <div class="wrap">
    <!-- Regra do guia de marca: história real, com autorização. Nunca expor acidente ou trabalhador. -->
    {caso * 2}
  </div>
</section>

"""
    pagina("clientes.html", "Histórias de clientes · Vetor SST",
           "Histórias reais de empresas atendidas pela Vetor SST, contadas com autorização: a situação, o que a Vetor fez e o resultado.",
           "clientes", corpo)


def conteudo():
    cartoes = ""
    for nome, publico, desc, link in EDITORIAS:
        fim = f'<a class="link-seta" href="{{r}}{link}">Ver {SETA}</a>' if link else '<span class="em-breve">Em breve</span>'
        cartoes += f'<article class="editoria surge"><p class="editoria-publico">{publico}</p><h3>{nome}</h3><p>{desc}</p>{fim}</article>'
    def chave(cat):
        return cat.lower().replace(" ", "-")

    itens = ""
    for n in NOTICIAS:
        quando = f'<time>{n["data"]}</time>' if n["data"] else '<span class="em-breve">Em breve</span>'
        if n["data"] and n.get("texto"):
            href = f'{{r}}noticias/{n["slug"]}.html'
            titulo = f'<a href="{href}">{n["titulo"]}</a>'
            fonte = f'<a class="link-seta" href="{href}">Ler a notícia {SETA}</a>'
        elif n["data"] and n.get("link"):
            externo = f'href="{n["link"]}" target="_blank" rel="noopener"'
            titulo = f'<a {externo}>{n["titulo"]}</a>'
            fonte = f'<a class="link-seta" {externo}>Ler{" em " + n["fonte"] if n.get("fonte") else ""} {SETA}</a>'
        else:
            titulo, fonte = n["titulo"], ""
        itens += (f'<li class="noticia surge" data-categoria="{chave(n["categoria"])}">'
                  f'<div class="noticia-meta"><span class="noticia-cat">{n["categoria"]}</span>{quando}</div>'
                  f'<div><h3>{titulo}</h3><p>{n["resumo"]}</p>{fonte}</div></li>')
    filtros = '<button type="button" class="ativo" data-filtro="todas" aria-pressed="true">Todas</button>' + "".join(
        f'<button type="button" data-filtro="{chave(c)}" aria-pressed="false">{c}</button>'
        for c in CATEGORIAS_NOTICIA if any(n["categoria"] == c for n in NOTICIAS))

    corpo = topo_interno([("Conteúdo", None)], "Conteúdo",
                         "SST explicada com calma.",
                         "Textos curtos para quem cuida de uma empresa e não tem tempo de ler norma inteira. Cada um responde uma pergunta real do atendimento e termina com o próximo passo.") + f"""
<section class="destaque-siglas">
  <div class="wrap siglas-faixa-grade">
    <div>
      <h2 class="titulo surge">Sigla em 30 segundos.</h2>
      <p class="lead surge">As principais siglas de Saúde e Segurança do Trabalho (SST), cada uma explicada em uma frase.</p>
      <a class="link-seta surge" href="{{r}}siglas.html">Ver todas as siglas {SETA}</a>
    </div>
    <ul class="siglas-nuvem surge">{"".join(f'<li><a href="{{r}}siglas.html#{sg.lower().replace("-", "")}"><b>{sg}</b><span>{nome}</span></a></li>' for sg, nome, _, _ in SIGLAS[1:11])}</ul>
  </div>
</section>

<section class="noticias" id="noticias">
  <div class="wrap">
    <h2 class="titulo surge">Notícias de SST.</h2>
    <p class="lead surge">Mudanças em normas, no eSocial e na fiscalização, explicadas pela equipe técnica da Vetor e sempre com a fonte oficial.</p>
    <div class="noticias-filtros surge" role="group" aria-label="Filtrar notícias por assunto">{filtros}</div>
    <ul class="noticias-lista">{itens}</ul>
  </div>
</section>
"""
    pagina("conteudo.html", "Conteúdo · Vetor SST",
           "Textos curtos da Vetor SST sobre Saúde e Segurança do Trabalho: siglas explicadas, normas novas, prazos vencidos e mitos.",
           "conteudo", corpo)


def noticia(n):
    fontes = "".join(
        f'<li><a href="{url}" target="_blank" rel="noopener">{nome}</a>{f" <span>({data})</span>" if data else ""}</li>'
        for nome, url, data in n["fontes"])
    corpo = topo_interno([("Conteúdo", "{r}conteudo.html"), ("Notícias", "{r}conteudo.html#noticias")],
                         n["categoria"], n["titulo"], n["resumo"]) + f"""
<section class="artigo">
  <div class="wrap artigo-grade">
    <article class="artigo-texto">
      {n["texto"]}
      <p class="artigo-nota">Conteúdo informativo, com orientação técnica geral. Não é parecer jurídico. A aplicação ao seu caso depende da atividade, do número de empregados e do grau de risco da empresa: <a href="{{r}}contato.html">fale com a equipe técnica da Vetor</a>.</p>
    </article>
    <aside class="artigo-lado">
      <dl>
        <dt>Publicado em</dt><dd><time>{n["data"]}</time></dd>
        <dt>Assunto</dt><dd>{n["categoria"]}</dd>
      </dl>
      <p class="artigo-fontes-titulo">Fontes</p>
      <ol class="artigo-fontes">{fontes}</ol>
      <a class="link-seta" href="{{r}}conteudo.html#noticias">Todas as notícias {SETA}</a>
    </aside>
  </div>
</section>
"""
    pagina(f'noticias/{n["slug"]}.html', f'{n["titulo"].rstrip(".")} · Vetor SST',
           n["resumo"], "conteudo", corpo)


def carreiras():
    areas = [
        ("vetor-escudo", "Técnica", "Técnicos e engenheiros de segurança do trabalho e médicos do trabalho. Vão a campo, fazem os programas e os laudos."),
        ("vetor-equipe", "Atendimento e comercial", "Quem conversa com as empresas, entende o que cada uma precisa e acompanha o dia a dia."),
        ("vetor-checklist", "Administrativo e financeiro", "Quem mantém a casa em ordem: agenda, contratos, cobrança e conta paga no dia."),
    ]
    corpo = topo_interno([("Carreiras", None)], "Trabalhe na Vetor",
                         "Gente que cuida de quem trabalha.",
                         "A Vetor é feita de quem prefere chegar antes do problema. Se esse é o seu jeito de trabalhar, a gente quer conhecer você.") + f"""
<section class="texto-longo">
  <div class="wrap texto-grade">
    <div>
      <h2 class="titulo surge">Responsabilidade de verdade, em time.</h2>
    </div>
    <div class="prosa surge">
      <p>Aqui cada prazo tem dono. Quando o Vepro avisa que algo vai vencer, alguém da Vetor já sabe o que fazer, e faz junto com o cliente.</p>
      <p>Isso pede gente que fala com sinceridade, mesmo quando a notícia não é boa, que explica sigla sem falar difícil e que trata trabalhador e empresa como gente do mesmo lado.</p>
      <p>[CONFIRMAR: o que a Vetor oferece a quem trabalha aqui, como formato de trabalho, benefícios e desenvolvimento.]</p>
    </div>
  </div>
</section>

<section class="areas">
  <div class="wrap">
    <h2 class="titulo surge">Onde você pode entrar.</h2>
    <div class="recursos-grade">{"".join(f'<article class="surge"><img src="{{r}}assets/icones/{ic}.svg" alt="" aria-hidden="true"><h3>{n}</h3><p>{d}</p></article>' for ic, n, d in areas)}</div>
  </div>
</section>

<section class="valores">
  <div class="wrap">
    <h2 class="titulo surge">Seis valores, todo dia.</h2>
    <ul class="valores-grade">{"".join(f'<li class="surge"><img src="{{r}}assets/icones/{ic}-negativo.svg" alt="" aria-hidden="true"><span>{v}</span></li>' for v, ic in VALORES)}</ul>
  </div>
</section>

<section class="vagas">
  <div class="wrap perguntas-grade">
    <div>
      <h2 class="titulo surge">Vagas abertas.</h2>
    </div>
    <div class="surge">
      <div class="vagas-vazio">
        <p class="lead">As vagas abertas da Vetor são publicadas na página da empresa no LinkedIn, com a descrição de cada função e a forma de candidatura.</p>
        <a class="link-seta" href="{CONTATO["linkedin"].rstrip("/")}/jobs/" target="_blank" rel="noopener">Ver vagas no LinkedIn {SETA}</a>
      </div>
      <p class="lead">Não achou uma vaga para você? Mande uma mensagem com o assunto Trabalhe na Vetor. A equipe guarda o contato para as próximas oportunidades.</p>
      <a class="btn btn-noite vagas-btn" href="{{r}}contato.html?assunto=carreiras">Mandar mensagem {SETA}</a>
    </div>
  </div>
</section>
"""
    pagina("carreiras.html", "Trabalhe na Vetor · Vetor SST",
           "Trabalhe na Vetor SST: como é trabalhar aqui, as áreas da empresa, os valores e as vagas abertas.",
           "carreiras", corpo)


def pagina_legal(arquivo, titulo_aba, descricao, titulo, lead, secoes):
    indice = "".join(f'<li><a href="#{sid}">{nome}</a></li>' for sid, nome, _ in secoes)
    texto = "".join(f'<section id="{sid}"><h2>{nome}</h2>{html}</section>' for sid, nome, html in secoes)
    corpo = topo_interno([(titulo, None)], "", titulo, lead) + f"""
<section class="legal">
  <div class="wrap legal-grade">
    <aside class="legal-lado">
      <p class="legal-data">Última atualização: [CONFIRMAR: dd/mm/aaaa]</p>
      <nav aria-label="Nesta página"><p>Nesta página</p><ol>{indice}</ol></nav>
    </aside>
    <div class="legal-texto">
      <!-- RASCUNHO para revisão do jurídico da Vetor antes de publicar. Não é texto final. -->
      {texto}
    </div>
  </div>
</section>
"""
    pagina(arquivo, titulo_aba, descricao, "", corpo)


def privacidade():
    secoes = [
        ("quem", "Quem cuida dos seus dados", f"<p>Esta política explica como a Vetor SST, CNPJ {CONTATO['cnpj']}, com sede em {CONTATO['endereco']}, trata os dados pessoais recebidos por este site. Ela segue a Lei Geral de Proteção de Dados Pessoais (LGPD), Lei nº 13.709/2018.</p>"),
        ("coleta", "Quais dados o site recebe", "<p>O site só recebe dados pessoais quando você preenche o formulário de contato: nome, empresa, e-mail, telefone, assunto e a mensagem que você escreveu.</p><p>[CONFIRMAR: se o site usar ferramentas de análise de visitas ou cookies que não sejam necessários ao funcionamento, descrever aqui quais são e para que servem.]</p>"),
        ("uso", "Para que os dados são usados", "<p>Para responder a sua mensagem e dar seguimento ao assunto que você escolheu. Quando o assunto é Trabalhe na Vetor, os dados também servem para considerar você em processos seletivos.</p><p>A Vetor não vende dados pessoais e não usa os dados do formulário para outra finalidade sem avisar você antes.</p>"),
        ("base", "Base legal", "<p>[CONFIRMAR com o jurídico: a base legal de cada tratamento, entre as hipóteses do art. 7º da LGPD.]</p>"),
        ("compartilhamento", "Com quem os dados são compartilhados", "<p>Os dados ficam com a equipe da Vetor que vai atender o seu pedido. [CONFIRMAR: fornecedores que recebem os dados, como serviço de e-mail, hospedagem do site e sistema de atendimento.]</p>"),
        ("guarda", "Por quanto tempo os dados ficam guardados", "<p>[CONFIRMAR: prazo de guarda das mensagens de contato e dos currículos recebidos.]</p><p>Depois desse prazo, os dados são apagados, salvo quando a lei exigir que sejam mantidos.</p>"),
        ("direitos", "Seus direitos", "<p>A LGPD, no art. 18, garante a você, entre outros direitos: confirmar se a Vetor trata dados seus, ter acesso a eles, corrigir dados incompletos ou errados, pedir que sejam apagados quando não forem mais necessários e revogar o consentimento, quando o tratamento depender dele.</p><p>Para exercer qualquer um desses direitos, fale com o encarregado de dados da Vetor.</p>"),
        ("encarregado", "Encarregado de dados", "<p>O encarregado é a pessoa que responde por proteção de dados na Vetor (LGPD, art. 41).</p><p>Nome: [CONFIRMAR]<br>E-mail: [CONFIRMAR]</p>"),
        ("seguranca", "Segurança", "<p>A Vetor adota medidas técnicas e administrativas para proteger os dados contra acesso não autorizado, perda ou uso indevido. [CONFIRMAR: medidas adotadas, sem detalhes que exponham a segurança.]</p>"),
        ("vepro", "Dados tratados no Vepro e nos serviços", "<p>Esta política vale para o site. Os dados de trabalhadores tratados nos serviços de Saúde e Segurança do Trabalho e no Vepro, como exames e atestados, seguem o contrato de cada cliente e regras próprias. [CONFIRMAR: indicar onde o cliente encontra essas regras.]</p>"),
        ("mudancas", "Mudanças nesta política", "<p>Esta política pode mudar. A data da última atualização fica no topo da página.</p>"),
    ]
    pagina_legal("privacidade.html", "Política de privacidade · Vetor SST",
                 "Como a Vetor SST trata os dados pessoais recebidos pelo site, conforme a LGPD.",
                 "Política de privacidade",
                 "Quais dados o site recebe, para que servem e como você exerce os seus direitos.",
                 secoes)


def termos():
    secoes = [
        ("aceite", "Sobre estes termos", "<p>Estes termos valem para quem usa o site da Vetor SST. Ao navegar no site, você concorda com eles.</p>"),
        ("conteudo", "O conteúdo do site", "<p>Os textos do site explicam temas de Saúde e Segurança do Trabalho de forma geral. São informativos: não substituem a avaliação técnica de cada empresa nem são parecer jurídico.</p><p>As normas mudam. A Vetor revisa o conteúdo, mas a aplicação ao seu caso depende da atividade, do número de empregados e do grau de risco da empresa. Para decidir, fale com a equipe técnica.</p>"),
        ("marca", "Marca e direitos autorais", "<p>A marca Vetor, a marca Vepro, os textos, as imagens e os elementos visuais do site pertencem à Vetor SST. Você pode compartilhar links e citar trechos com a fonte. Outros usos precisam de autorização.</p>"),
        ("uso", "Uso do site", "<p>Não é permitido usar o site para enviar conteúdo falso, ofensivo ou ilegal, nem tentar acessar áreas ou sistemas sem autorização.</p>"),
        ("links", "Links para outros sites", "<p>O site pode ter links para sites de terceiros, como órgãos do governo. A Vetor não responde pelo conteúdo desses sites.</p>"),
        ("vepro", "Vepro e serviços contratados", "<p>O uso do Vepro e a prestação dos serviços seguem o contrato firmado com cada cliente, e não estes termos.</p>"),
        ("privacidade", "Privacidade", '<p>O tratamento de dados pessoais está descrito na <a href="{r}privacidade.html">Política de privacidade</a>.</p>'),
        ("mudancas", "Mudanças nestes termos", "<p>Estes termos podem mudar. A data da última atualização fica no topo da página.</p>"),
        ("foro", "Lei e foro", "<p>Estes termos seguem a lei brasileira. [CONFIRMAR com o jurídico: foro escolhido.]</p>"),
    ]
    pagina_legal("termos.html", "Termos de uso · Vetor SST",
                 "Termos de uso do site da Vetor SST.",
                 "Termos de uso",
                 "As regras para usar este site e o que o conteúdo dele é, e não é.",
                 secoes)


if __name__ == "__main__":
    inicio()
    sobre()
    servicos_hub()
    for s in SERVICOS:
        servico(s)
    vepro()
    siglas()
    contato()
    clientes()
    conteudo()
    for n in NOTICIAS:
        if n["data"] and n.get("texto"):
            noticia(n)
    carreiras()
    privacidade()
    termos()
