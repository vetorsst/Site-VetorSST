# Conteúdo do site da Vetor SST.
# Edite aqui e rode:  python _gerador/gerar.py
# Regras do guia de marca: sem travessão, sem caixa alta para ênfase, sigla explicada na primeira vez,
# nenhum número, preço, cliente ou norma inventados. Dado que falta: [CONFIRMAR: ...].
# Textos técnicos e "Base legal" são rascunho para revisão do responsável técnico da Vetor.

CONTATO = {
    "whatsapp": "(51) 99790-5524",
    "whatsapp_link": "https://wa.me/5551997905524",
    "email": "contato@vetorsst.com.br",
    "email_link": "mailto:contato@vetorsst.com.br",
    "endereco": "Porto Alegre/RS · [CONFIRMAR: endereço]",
    "horario": "Das 8h às 18h",
    "cnpj": "53.747.600/0001-84",
    "instagram": "https://www.instagram.com/vetorsst/",
    "linkedin": "https://br.linkedin.com/company/vetorsst",
    # Endereço de login do Vepro. Enquanto estiver vazio, o link "Área do cliente Vepro" não aparece no site.
    "vepro_acesso": "https://clientes.vetorsst.com.br",
}

# Avaliações do Google na página inicial (seção "O que dizem os clientes da Vetor").
# Passo a passo no README.md, seção "Avaliações do Google". Enquanto os dois campos
# estiverem vazios, a seção mostra um aviso [CONECTAR] no lugar das avaliações.
GOOGLE = {
    "chave_api": "",  # chave do Google Cloud (Maps JavaScript API + Places API (New)), restrita ao domínio do site
    "place_id": "",   # Place ID do perfil da Vetor SST no Google Maps, ex.: ChIJ...
}

GRUPOS = [
    ("programas", "Programas e laudos", "O mapa dos riscos e os documentos que provam o que a empresa faz com eles."),
    ("saude", "Saúde ocupacional", "Os exames certos para cada função, no tempo certo."),
    ("pessoas", "Treinamentos e comissões", "Gente preparada e prevenção feita por quem está dentro."),
    ("esocial", "eSocial", "A informação de SST chegando ao governo no prazo."),
]

# Cada serviço vira uma página em servicos/<slug>.html
SERVICOS = [
    {
        "slug": "pgr", "grupo": "programas", "sigla": "PGR", "icone": "vetor-escudo",
        "nome": "Programa de Gerenciamento de Riscos",
        "titulo": "Saiba o que pode dar errado antes de dar.",
        "definicao": "O Programa de Gerenciamento de Riscos (PGR) é o mapa dos riscos da sua empresa e do que fazer com cada um.",
        "cena": "Uma empilhadeira divide o corredor com quem separa pedidos. Todo mundo sabe que é arriscado, mas ninguém escreveu isso em lugar nenhum. O PGR é onde isso vira plano: qual é o risco, quem está exposto e o que a empresa faz a respeito.",
        "quem": "Empresas com empregados registrados precisam gerenciar os riscos do trabalho. Algumas microempresas e empresas de pequeno porte podem ter tratamento diferenciado, conforme o grau de risco e a atividade. A equipe da Vetor confere o enquadramento de cada empresa.",
        "entra": [
            "Visita técnica aos ambientes de trabalho",
            "Inventário de riscos por setor e por função",
            "Plano de ação, com responsável e prazo para cada medida",
            "Revisão quando algo muda: nova função, novo processo, novo equipamento ou acidente",
            "Prazos de revisão cadastrados no Vepro, com aviso antes de vencer",
        ],
        "base": "NR-1, Disposições gerais e gerenciamento de riscos ocupacionais.",
        "resultado": [
            "O inventário de riscos de cada setor e função, por escrito",
            "Um plano de ação com responsável e prazo para cada medida",
            "A data da próxima revisão acompanhada no Vepro",
            "O documento pronto para mostrar quando pedirem",
        ],
        "relacionados": ["riscos-psicossociais", "pcmso", "ltcat"],
    },
    {
        "slug": "riscos-psicossociais", "grupo": "programas", "sigla": "NR-1", "icone": "vetor-coracao-batimento",
        "nome": "Riscos psicossociais",
        "titulo": "Riscos psicossociais no mapa.",
        "definicao": "A NR-1, norma geral de gestão de riscos, agora também cobra riscos psicossociais.",
        "cena": "Meta que não fecha, jornada que não acaba, conflito sem mediação. Isso também adoece quem trabalha, e agora faz parte do gerenciamento de riscos da empresa.",
        "quem": "As empresas que precisam ter o Programa de Gerenciamento de Riscos (PGR) passam a considerar também os fatores psicossociais. O trabalho é feito junto com o RH, com calma e com saída.",
        "entra": [
            "Levantamento com a equipe, por escuta e questionário",
            "Identificação dos fatores de risco psicossocial por setor",
            "Inclusão dos riscos no inventário do PGR",
            "Plano de ação construído com o RH e a liderança",
            "Acompanhamento das medidas no Vepro",
        ],
        "base": "NR-1, com a redação da Portaria MTE nº 1.419/2024. [CONFIRMAR com o responsável técnico]",
        "resultado": [
            "Os fatores psicossociais identificados por setor",
            "Esses riscos incluídos no inventário do PGR",
            "Um plano de ação combinado com o RH e a liderança",
            "As medidas acompanhadas no Vepro",
        ],
        "relacionados": ["pgr", "cipa", "pcmso"],
    },
    {
        "slug": "ltcat", "grupo": "programas", "sigla": "LTCAT", "icone": "vetor-industria",
        "nome": "Laudo Técnico das Condições do Ambiente de Trabalho",
        "titulo": "Os riscos medidos, para a aposentadoria especial.",
        "definicao": "O Laudo Técnico das Condições do Ambiente de Trabalho (LTCAT) é o laudo que mede os riscos para a aposentadoria especial.",
        "cena": "Anos depois de sair da empresa, um ex-funcionário pede aposentadoria especial. O INSS quer saber a que ele esteve exposto. A resposta está no LTCAT, se ele foi feito.",
        "quem": "Empresas com trabalhadores expostos a agentes nocivos, como ruído, calor, produtos químicos ou agentes biológicos. O laudo é a base do Perfil Profissiográfico Previdenciário (PPP).",
        "entra": [
            "Avaliação dos ambientes e das atividades",
            "Medições quantitativas, quando o agente exige",
            "Laudo assinado por engenheiro de segurança ou médico do trabalho",
            "Atualização quando o ambiente ou o processo muda",
        ],
        "base": "Lei nº 8.213/1991, art. 58.",
        "resultado": [
            "O laudo assinado por profissional habilitado",
            "A base técnica para o PPP de cada trabalhador",
            "O aviso para atualizar quando o ambiente mudar",
        ],
        "relacionados": ["ppp", "pgr", "esocial"],
    },
    {
        "slug": "ppp", "grupo": "programas", "sigla": "PPP", "icone": "vetor-checklist",
        "nome": "Perfil Profissiográfico Previdenciário",
        "titulo": "O histórico de cada trabalhador, guardado.",
        "definicao": "O Perfil Profissiográfico Previdenciário (PPP) é o histórico de riscos de cada trabalhador.",
        "cena": "O funcionário pede as contas e, junto, o PPP. Quando tudo está registrado, o documento sai sem correria.",
        "quem": "Empresas com trabalhadores expostos a agentes nocivos. Hoje o PPP é formado a partir das informações enviadas ao eSocial, por isso os dados precisam estar certos lá.",
        "entra": [
            "Conferência das informações de exposição de cada trabalhador",
            "Ligação com o LTCAT e com os eventos enviados ao eSocial",
            "Histórico guardado no Vepro",
        ],
        "base": "Lei nº 8.213/1991, art. 58, § 4º.",
        "resultado": [
            "O histórico de exposição de cada trabalhador organizado",
            "As informações coerentes com o LTCAT e com o eSocial",
            "O documento pronto quando o trabalhador pedir",
        ],
        "relacionados": ["ltcat", "esocial", "pgr"],
    },
    {
        "slug": "pcmso", "grupo": "saude", "sigla": "PCMSO", "icone": "vetor-estetoscopio",
        "nome": "Programa de Controle Médico de Saúde Ocupacional",
        "titulo": "Cada função com o exame certo.",
        "definicao": "O Programa de Controle Médico de Saúde Ocupacional (PCMSO) é o plano de exames de cada função.",
        "cena": "O motorista faz um exame, a recepcionista faz outro. Quem decide qual exame cada função precisa, e de quanto em quanto tempo, é o PCMSO.",
        "quem": "Empresas com empregados registrados. O programa nasce dos riscos levantados no Programa de Gerenciamento de Riscos (PGR), por isso os dois andam juntos.",
        "entra": [
            "Programa elaborado por médico do trabalho",
            "Exames definidos por função, a partir do PGR",
            "Calendário dos exames periódicos",
            "Relatório analítico anual",
            "Prazos dos exames cadastrados no Vepro",
        ],
        "base": "NR-7, Programa de Controle Médico de Saúde Ocupacional.",
        "resultado": [
            "O programa com os exames de cada função",
            "O calendário dos exames periódicos",
            "O relatório analítico anual",
            "Cada prazo de exame com aviso no Vepro",
        ],
        "relacionados": ["aso", "pgr", "esocial"],
    },
    {
        "slug": "aso", "grupo": "saude", "sigla": "ASO", "icone": "vetor-cruz-saude",
        "nome": "Atestado de Saúde Ocupacional",
        "titulo": "Gente liberada para trabalhar.",
        "definicao": "O Atestado de Saúde Ocupacional (ASO) é o atestado que libera o trabalhador para a função.",
        "cena": "O contratado começa na segunda. Na sexta à tarde, alguém lembra que ele não fez o exame admissional. O trabalho da Vetor é que essa sexta não aconteça.",
        "quem": "Todo trabalhador registrado passa por exames na admissão, periodicamente, no retorno ao trabalho, na mudança de risco e na demissão. Cada um gera um ASO.",
        "entra": [
            "Agendamento dos exames",
            "ASO emitido e guardado no Vepro",
            "Aviso antes de o exame periódico vencer",
            "Envio das informações ao eSocial",
        ],
        "base": "NR-7, Programa de Controle Médico de Saúde Ocupacional.",
        "resultado": [
            "O atestado de cada exame emitido e guardado",
            "O aviso antes do próximo exame periódico",
            "As informações do exame enviadas ao eSocial",
        ],
        "relacionados": ["pcmso", "esocial", "treinamentos"],
    },
    {
        "slug": "treinamentos", "grupo": "pessoas", "sigla": "NR", "icone": "vetor-treinamento",
        "nome": "Treinamentos das Normas Regulamentadoras",
        "titulo": "Seu time treinado e com certificado em dia.",
        "definicao": "As Normas Regulamentadoras (NR) são as regras de segurança do Ministério do Trabalho. Várias delas exigem treinamento.",
        "cena": "Quem trabalha em altura precisa do treinamento antes de subir. Se o certificado estiver vencido, ninguém sobe.",
        "quem": "Depende das atividades da empresa. Trabalho em altura, eletricidade, máquinas e espaços confinados são exemplos de atividades com treinamento próprio. [CONFIRMAR: lista de treinamentos que a Vetor oferece]",
        "entra": [
            "Levantamento de quais treinamentos cada função precisa",
            "Turmas de formação e de reciclagem",
            "Certificado de cada participante",
            "Aviso antes da reciclagem, pelo Vepro",
        ],
        "base": "NR-1 (capacitação e treinamento em SST) e as NRs específicas de cada atividade.",
        "resultado": [
            "A lista de treinamentos que cada função precisa",
            "O certificado de cada participante",
            "A data da reciclagem com aviso no Vepro",
        ],
        "relacionados": ["cipa", "pgr", "aso"],
    },
    {
        "slug": "cipa", "grupo": "pessoas", "sigla": "CIPA", "icone": "vetor-equipe",
        "nome": "Comissão Interna de Prevenção de Acidentes e de Assédio",
        "titulo": "A prevenção com gente de dentro.",
        "definicao": "A Comissão Interna de Prevenção de Acidentes e de Assédio (CIPA) reúne funcionários que cuidam da prevenção.",
        "cena": "A eleição da CIPA tem calendário, edital e prazo. Perder uma data pode significar refazer o processo inteiro.",
        "quem": "A obrigação e o tamanho da comissão dependem do número de empregados e do grau de risco da atividade. Empresas abaixo do mínimo podem precisar indicar um representante. A Vetor faz esse dimensionamento.",
        "entra": [
            "Dimensionamento da comissão",
            "Processo eleitoral, do edital à posse",
            "Treinamento dos membros",
            "Calendário de reuniões e registro das atas",
            "Ações de prevenção ao assédio",
        ],
        "base": "NR-5, Comissão Interna de Prevenção de Acidentes e de Assédio.",
        "resultado": [
            "A comissão dimensionada para a empresa",
            "O processo eleitoral documentado, do edital à posse",
            "Os membros treinados e as atas registradas",
        ],
        "relacionados": ["treinamentos", "riscos-psicossociais", "pgr"],
    },
    {
        "slug": "esocial", "grupo": "esocial", "sigla": "eSocial", "icone": "vetor-documento-aprovado",
        "nome": "Eventos de SST no eSocial",
        "titulo": "Os envios de SST no prazo.",
        "definicao": "O eSocial é o sistema do governo onde a empresa envia os dados de Saúde e Segurança do Trabalho (SST).",
        "cena": "O exame foi feito, o laudo existe, mas a informação não chegou ao eSocial. Para o governo, é como se não tivesse acontecido.",
        "quem": "Empresas com empregados registrados. Os eventos de SST tratam de acidentes de trabalho, exames ocupacionais e exposição a agentes nocivos.",
        "entra": [
            "Comunicação de Acidente de Trabalho (CAT), evento S-2210",
            "Monitoramento da saúde do trabalhador, evento S-2220",
            "Condições ambientais do trabalho, evento S-2240",
            "Conferência dos dados, acompanhamento dos retornos e correções",
        ],
        "base": "Leiautes do eSocial, eventos de SST.",
        "resultado": [
            "Os eventos de SST enviados no prazo",
            "Os retornos do governo acompanhados",
            "As correções feitas quando algo volta com erro",
        ],
        "relacionados": ["aso", "ltcat", "ppp"],
    },
]

SIGLAS = [
    ("SST", "Saúde e Segurança do Trabalho", "O cuidado com a saúde e a segurança de quem trabalha.", None),
    ("PGR", "Programa de Gerenciamento de Riscos", "O mapa dos riscos e do que fazer com cada um.", "pgr"),
    ("PCMSO", "Programa de Controle Médico de Saúde Ocupacional", "O plano de exames de cada função.", "pcmso"),
    ("LTCAT", "Laudo Técnico das Condições do Ambiente de Trabalho", "O laudo que mede os riscos para a aposentadoria especial.", "ltcat"),
    ("ASO", "Atestado de Saúde Ocupacional", "O atestado que libera o trabalhador para a função.", "aso"),
    ("eSocial", "Sistema do governo", "Onde a empresa envia os dados de SST.", "esocial"),
    ("NR", "Norma Regulamentadora", "As regras de segurança do Ministério do Trabalho.", "treinamentos"),
    ("NR-1", "Norma geral de gestão de riscos", "Agora também cobra riscos psicossociais.", "riscos-psicossociais"),
    ("CIPA", "Comissão Interna de Prevenção de Acidentes e de Assédio", "Funcionários que cuidam da prevenção.", "cipa"),
    ("CAT", "Comunicação de Acidente de Trabalho", "O aviso oficial de um acidente.", "esocial"),
    ("PPP", "Perfil Profissiográfico Previdenciário", "O histórico de riscos de cada trabalhador.", "ppp"),
    ("EPI", "Equipamento de proteção individual", "O que o trabalhador usa para se proteger.", None),
    ("SESMT", "Serviço Especializado em Segurança e Medicina do Trabalho", "O time próprio que empresas maiores precisam ter.", None),
    ("FAP", "Fator Acidentário de Prevenção", "Aumenta ou reduz o imposto sobre a folha conforme os acidentes.", None),
    ("DP", "Departamento pessoal", "A área que cuida de folha, admissão e documentos do funcionário.", None),
]

# Editorias do guia de marca, seção 8. "pagina" aponta para onde a editoria já existe no site.
EDITORIAS = [
    ("Sigla em 30 segundos", "Para quem quer entender rápido", "Uma sigla de SST explicada em uma frase, sem falar difícil.", "siglas.html"),
    ("Venceu, e agora?", "Para o dono e o RH", "Quando um prazo passa: o que fazer hoje, explicado em passos.", None),
    ("Norma do mês", "Para RH e SST", "O que mudou numa Norma Regulamentadora e o que isso pede da empresa.", None),
    ("Mito ou verdade", "Para o dono", "As frases que todo mundo repete sobre segurança do trabalho, conferidas.", None),
    ("Por dentro do Vepro", "Para RH e financeiro", "Como o sistema da Vetor acompanha prazos, na prática.", "vepro.html"),
    ("Clientes em dia", "Para todos", "Histórias reais de empresas atendidas, contadas com autorização.", "clientes.html"),
]

# Pautas de exemplo do guia de marca. Ainda sem texto publicado.
# Canal de notícias de SST (página Conteúdo). A mais recente primeiro.
# Cada notícia: data (dd/mm/aaaa, ou "" enquanto não for publicada), categoria (uma de
# CATEGORIAS_NOTICIA), título, resumo, nome da fonte e link (fonte oficial ou texto da Vetor).
# Sem data e sem link, a notícia aparece como "Em breve". Passo a passo no README.md.
# Toda notícia sobre norma, eSocial ou prazo legal passa pelo responsável técnico antes de publicar.
CATEGORIAS_NOTICIA = ["Normas", "eSocial", "Fiscalização", "Prazos", "Mito ou verdade"]

NOTICIAS = [
    {"data": "", "categoria": "Normas", "titulo": "NR-1 e risco psicossocial: o que muda.",
     "resumo": "[CONFIRMAR: resumo revisado pelo responsável técnico, com a portaria e o item da NR-1.]",
     "fonte": "", "link": ""},
    {"data": "", "categoria": "Prazos", "titulo": "O ASO venceu. Os 3 passos de hoje.",
     "resumo": "[CONFIRMAR: resumo revisado pelo responsável técnico.]",
     "fonte": "", "link": ""},
    {"data": "", "categoria": "Mito ou verdade", "titulo": "Só obra precisa de segurança do trabalho? Mito.",
     "resumo": "[CONFIRMAR: resumo revisado pelo responsável técnico.]",
     "fonte": "", "link": ""},
]
