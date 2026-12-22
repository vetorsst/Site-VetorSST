# Site institucional da Vetor SST

Site estático (HTML, CSS e JS), sem dependências.

## Como editar

As páginas HTML são geradas. Não edite os `.html` direto.

1. Edite o conteúdo em `_gerador/conteudo.py` ou a estrutura em `_gerador/gerar.py`.
2. Na pasta do site, rode: `python _gerador/gerar.py`
3. Abra `index.html` no navegador para conferir.

Estilos em `css/site.css` e comportamento em `js/site.js` são editados direto.

## Pendências

Trechos marcados com `[CONFIRMAR: ...]` esperam dado real da Vetor.
Trechos marcados com `[CONECTAR: ...]` esperam uma integração (veja abaixo).
As fotos da equipe ainda não foram escolhidas. Na página inicial (seção "Equipe técnica", em `inicio()`) e em Quem somos (seção do time, em `sobre()`), os quadros `[espaço para foto]` marcam onde entram. Para colocar uma foto, salve-a em `assets/fotos/` (retrato, proporção 4:5, até uns 900 px de largura) e troque o `<figure class="... foto-espaco">` por `<figure class="intro-foto"><img src="{{r}}assets/fotos/NOME.jpg" alt="..." width="900" height="1125" loading="lazy"></figure>` (ou `time-foto` na página Quem somos).
As páginas `privacidade.html` e `termos.html` são rascunho e precisam de revisão do jurídico.
O link "Área do cliente Vepro" só aparece quando `CONTATO["vepro_acesso"]` em `_gerador/conteudo.py` tiver o endereço de login do Vepro.

## Notícias de SST

A página Conteúdo tem um canal de notícias (seção `#noticias`). As notícias ficam na lista `NOTICIAS` em `_gerador/conteudo.py`, a mais recente primeiro. Cada notícia com texto ganha página própria em `noticias/<slug>.html`. Para publicar uma, acrescente no topo da lista:

```python
{"data": "22/12/2026", "categoria": "Normas", "slug": "titulo-curto-sem-acento",
 "titulo": "Título curto e direto.",
 "resumo": "Duas ou três frases: o que muda e para quem. Aparece na lista e no topo da página.",
 "texto": """
<p>Parágrafo de abertura.</p>
<h2>Intertítulo</h2>
<ul><li>Item de lista.</li></ul>
""",
 "fontes": [
     ("Veículo: título da matéria", "https://...", "dd/mm/aaaa"),
 ]},
```

- `categoria` precisa ser uma das `CATEGORIAS_NOTICIA` (Normas, eSocial, Fiscalização, Prazos, Mito ou verdade). O filtro da página mostra só as categorias que têm notícia.
- `texto` aceita HTML simples: `<p>`, `<h2>`, `<ul>`, `<strong>` e tabela dentro de `<div class="tabela-rolagem">`.
- `fontes` aparece ao lado do texto, com link em aba nova. Prefira a fonte oficial (gov.br, Diário Oficial, STF, portal do eSocial) e, quando não houver, imprensa reconhecida. A data pode ficar `""`.
- Para apontar para um texto externo em vez de página própria, troque `slug`, `texto` e `fontes` por `"fonte": "gov.br", "link": "https://..."`.
- Sem `data`, a notícia aparece como "Em breve" e sem link.
- Notícia sobre norma, eSocial ou prazo legal cita a norma e passa pelo responsável técnico antes de publicar. Não use travessão (regra da marca).

Depois de editar, rode `python _gerador/gerar.py`.

## Avaliações do Google

A seção "O que dizem os clientes da Vetor", na página inicial, mostra as avaliações do perfil da Vetor SST no Google Maps. O código já está pronto em `js/site.js` (bloco "Avaliações do Google"). Falta só a configuração.

Enquanto não estiver configurada, a seção mostra o aviso `[CONECTAR: ...]`. Se a chave ou a busca falhar no site publicado, a seção inteira se esconde, sem mostrar erro ao visitante.

### Como ligar

1. No [Google Cloud Console](https://console.cloud.google.com/), crie um projeto da Vetor SST e ative o faturamento. A API cobra por uso e tem cota gratuita mensal: confira os valores atuais na página de preços do Google Maps Platform antes de ativar.
2. Ative duas APIs: **Maps JavaScript API** e **Places API (New)**.
3. Crie uma chave de API em *APIs e serviços > Credenciais* e restrinja a chave:
   - *Restrições de aplicativo*: **Referenciadores HTTP**, só com o domínio do site (ex.: `https://www.vetorsst.com.br/*`). A chave fica visível no código da página; sem essa restrição, qualquer pessoa pode usá-la e a conta é cobrada.
   - *Restrições de API*: só as duas APIs do passo 2.
4. Descubra o **Place ID** do perfil da Vetor no [Place ID Finder](https://developers.google.com/maps/documentation/javascript/examples/places-placeid-finder) (busque "Vetor SST" e copie o código que começa com `ChIJ`).
5. Preencha em `_gerador/conteudo.py`:
   ```python
   GOOGLE = {
       "chave_api": "SUA_CHAVE",
       "place_id": "ChIJ...",
   }
   ```
6. Rode `python _gerador/gerar.py` e publique.

Para testar no computador, abra o site por um servidor local (`python -m http.server 8000`, depois `http://localhost:8000`) e inclua `http://localhost:8000/*` nos referenciadores da chave durante o teste. Aberto direto do arquivo (`file://`), a chave restrita não funciona.

### Como funciona e regras do Google

- O navegador do visitante carrega a Maps JavaScript API e busca nota média, total de avaliações e as avaliações do lugar (`Place.fetchFields`). Nada é guardado no site.
- O Google devolve no máximo 5 avaliações e escolhe quais. O site mostra até 3 que tenham texto, na ordem do Google, sem filtrar por nota.
- As regras do Google Maps Platform pedem para mostrar o nome do autor e o texto sem edição, indicar que vêm do Google e não copiar as avaliações para o site. Não troque a busca ao vivo por texto fixo copiado do Google.
- Se a Vetor preferir esconder a chave, publique numa hospedagem com funções no servidor (Netlify, Vercel, Cloudflare) e faça a busca por lá.

## Marca

Cores, fonte, logos e fundos seguem o Manual de Identidade Visual e o guia de marca da Vetor SST (FAMOSO).
