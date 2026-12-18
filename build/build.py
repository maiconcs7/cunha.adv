#!/usr/bin/env python3
"""Gera as páginas de áreas e 'Entregas e Soluções' a partir dos dados abaixo.
Uso (na raiz do repositório):  python3 build/build.py
Edite só este arquivo para adicionar/alterar áreas ou serviços."""
import os, html

FRENTES = {
 "agronegocio": ("Agronegócio", "Questões do produtor rural: terra, crédito, contratos e meio ambiente."),
 "empresarial": ("Empresarial", "Apoio jurídico para a empresa nas relações com sócios, clientes, credores e o fisco."),
 "licitacoes": ("Licitações e contratos administrativos", "Atuação da empresa privada que participa de licitações ou contrata com o poder público."),
 "direito-digital": ("Direito digital e influenciadores", "Conteúdo, contas, provas e documentos no ambiente digital."),
 "pessoas-fisicas": ("Pessoas físicas", "Direitos previdenciários, trabalhistas, do consumidor e de família."),
}

# (frente, slug, nome, introdução, [(serviço, o que é, atuação judicial, atuação em negociação)])
AREAS = [
 ("agronegocio","regularizacao-rural","Regularização rural","Documentação e situação legal de imóveis rurais.",[
  ("Usucapião e retificação de área","Reconhecimento da propriedade de quem exerce a posse e correção de área e confrontações no registro.",
   "Ação de usucapião ou de retificação de registro, com prova da posse, memorial descritivo e citação dos confrontantes.",
   "Acordo com os confrontantes sobre os limites, o que pode permitir o pedido em cartório, sem processo judicial."),
  ("CAR, georreferenciamento e regularização ambiental","Cadastro e adequação do imóvel às exigências ambientais e registrais.",
   "Se houver negativa ou exigência indevida, medida judicial para garantir o andamento do pedido.",
   "Diálogo com o órgão ambiental e o cartório para cumprir exigências dentro dos prazos."),
  ("Análise documental na compra e venda de imóvel rural","Conferência de matrícula, certidões, georreferenciamento, ônus e regularidade ambiental antes do negócio.",
   "Ação para resolver vício descoberto depois da compra, como dívida, ônus ou área diferente da registrada.",
   "Condições do contrato, como retenção de parte do preço e prazos para regularização, negociadas com o vendedor.")]),
 ("agronegocio","credito-e-contratos-agrarios","Crédito e contratos agrários","Contratos da atividade rural e dívidas do produtor.",[
  ("Arrendamento, parceria e compra e venda de terras","Elaboração e revisão de contratos da atividade rural.",
   "Ação de despejo, cobrança ou rescisão quando o contrato é descumprido.",
   "Contrato claro desde o início e, havendo conflito, notificação e renegociação de prazo, valor ou forma de pagamento."),
  ("Dívidas rurais e CPR","Análise e defesa em cédulas, financiamentos e dívidas do produtor.",
   "Defesa em execução e ação revisional, discutindo juros, encargos e eventual abusividade, conforme o caso.",
   "Renegociação com banco ou credor, com novo prazo e novo cronograma de pagamento.")]),
 ("agronegocio","defesa-ambiental","Defesa ambiental","Autuações e licenças ligadas à atividade rural.",[
  ("Defesa em autos de infração","Impugnação de multas e embargos de áreas.",
   "Ação anulatória ou mandado de segurança, quando há ilegalidade no processo administrativo.",
   "Defesa administrativa e, quando cabível, termo de ajustamento de conduta."),
  ("Licenciamento ambiental","Acompanhamento de licenças da atividade rural e agroindustrial.",
   "Medida judicial se houver demora ou negativa sem fundamento.",
   "Atendimento das condicionantes e diálogo com o órgão licenciador.")]),
 ("agronegocio","tributacao-rural","Tributação rural","CBS, IBS e planejamento do produtor rural.",[
  ("Produtor rural e a CBS/IBS","Verificação do limite de R$ 3,6 milhões, da soma de receitas em estruturas societárias e da opção por ser contribuinte.",
   "Defesa quando o fisco enquadra o produtor como contribuinte.",
   "Simulação da opção por ser contribuinte e ajuste de contratos de safra com os compradores."),
  ("Planejamento tributário do produtor rural","Comparação entre atuar como pessoa física ou por meio de empresa, considerando a CBS, o IBS e o imposto de renda.",
   "Defesa se o fisco questionar a forma de tributação adotada, em processo administrativo ou ação anulatória.",
   "Simulação de cenários e escolha da estrutura, com registro do propósito negocial."),
  ("Defesa em autuações de ITR e contribuições rurais","Contestação de cobranças sobre o imposto territorial rural e sobre contribuições do produtor.",
   "Ação anulatória ou embargos à execução fiscal, discutindo base de cálculo, áreas isentas e prazos.",
   "Defesa administrativa e, quando vantajoso, parcelamento ou transação com o fisco.")]),
 ("empresarial","societario","Societário","Relações entre sócios e estrutura da empresa.",[
  ("Contrato social e acordo de sócios","Regras de gestão, divisão de resultados e saída de sócios.",
   "Ação para cumprir o acordo ou para dissolver parcialmente a sociedade, se o conflito não se resolve.",
   "Regras definidas antes do problema e, no conflito, mediação entre sócios."),
  ("Saída de sócio e apuração de haveres","Cálculo e pagamento do que cabe ao sócio que se retira.",
   "Ação de dissolução parcial, com perícia para apurar o valor devido.",
   "Acordo sobre valor e forma de pagamento, evitando uma perícia longa."),
  ("Holding e distribuição de lucros","Organização da participação societária e do fluxo de lucros dos sócios, diante da tributação de dividendos.",
   "Defesa se a estrutura for questionada pelo fisco ou em disputa familiar ou societária.",
   "Desenho da estrutura com propósito negocial, acordo de sócios e política de distribuição.")]),
 ("empresarial","contratos-empresariais","Contratos empresariais","Contratos com clientes, fornecedores, representantes e distribuidores.",[
  ("Elaboração e revisão de contratos","Cláusulas claras sobre prazo, pagamento, multa e rescisão.",
   "Em caso de descumprimento, ação de cobrança, execução ou resolução do contrato.",
   "Revisão preventiva e, no conflito, notificação extrajudicial e renegociação."),
  ("Rescisão de representação e distribuição","Encerramento de contratos de longa duração.",
   "Ação para cobrar comissões ou indenização devidas pela rescisão.",
   "Negociação das condições de encerramento e dos valores pendentes."),
  ("Revisão de contratos diante da reforma tributária","Cláusulas de preço, repasse de tributos e reequilíbrio em contratos de longa duração.",
   "Ação de revisão ou de cobrança de diferença quando o contrato não prevê o repasse e a outra parte recusa o ajuste.",
   "Aditivo contratual com regra de repasse dos novos tributos e atualização de preço.")]),
 ("empresarial","recuperacao-de-credito","Recuperação de crédito","Cobrança de valores devidos à empresa.",[
  ("Cobrança de clientes inadimplentes","Busca do pagamento de dívidas vencidas.",
   "Ação de cobrança, monitória ou execução, com pedido de penhora de bens.",
   "Notificação, protesto e proposta de pagamento parcelado, com garantias."),
  ("Execução e localização de bens","Pesquisa patrimonial do devedor.",
   "Penhora e medidas contra fraude à execução, quando há ocultação de bens.",
   "Acordo de pagamento em condições avaliadas junto com o cliente.")]),
 ("empresarial","recuperacao-judicial-e-falencia","Recuperação judicial e falência","Empresa em crise e credores de empresa em crise.",[
  ("Empresa devedora: recuperação judicial e extrajudicial","Reorganização das dívidas para manter a atividade.",
   "Pedido de recuperação judicial, elaboração do plano e acompanhamento até a votação dos credores.",
   "Conversa com credores para montar o plano; na recuperação extrajudicial, o acordo vem antes e é levado ao juiz para homologação."),
  ("Credor de empresa em recuperação ou falência","Defesa do crédito de quem tem valores a receber.",
   "Habilitação ou divergência de crédito e participação na assembleia de credores.",
   "Negociação do plano e das condições de recebimento.")]),
 ("empresarial","compliance-e-lgpd","Compliance e LGPD","Regras internas e proteção de dados.",[
  ("Adequação à LGPD e programas de compliance","Políticas, contratos e rotinas para tratar dados e prevenir irregularidades.",
   "Defesa em ações de titulares de dados e em procedimentos de fiscalização.",
   "Adequação interna (política, contratos, treinamentos) e solução de incidentes com o titular ou a autoridade."),
  ("Resposta a incidentes de segurança e vazamento de dados","Plano para conter o incidente, comunicar quem deve ser comunicado e reduzir os danos.",
   "Defesa em ações de titulares e em procedimentos da autoridade, com a demonstração das medidas tomadas.",
   "Comunicação à autoridade e aos titulares e acordo com os afetados, quando cabível."),
  ("Programa de integridade para quem contrata com o poder público","Regras internas, controles e treinamentos para prevenir fraudes e irregularidades em contratos públicos.",
   "Defesa da empresa em processo de responsabilização, apresentando o programa como fator de atenuação, conforme a lei.",
   "Implantação gradual do programa e diálogo com o órgão contratante sobre as exigências.")]),
 ("empresarial","tributario","Tributário","Cobrança de tributos e defesa do contribuinte.",[
  ("Defesa em autuações fiscais","Contestação de cobranças e multas do fisco.",
   "Ação anulatória, mandado de segurança ou embargos à execução fiscal.",
   "Defesa administrativa e, quando vantajoso, transação ou parcelamento."),
  ("Recuperação de tributos pagos a mais","Revisão de valores pagos indevidamente.",
   "Ação para reconhecer o direito e restituir ou compensar os valores.",
   "Pedido administrativo de restituição ou compensação."),
  ("Planejamento tributário e escolha de regime","Comparação entre Simples, Lucro Presumido e Lucro Real diante da CBS e do IBS, que começam em 2027.",
   "Se o fisco questionar o regime ou a estrutura adotada, defesa em processo administrativo ou ação anulatória.",
   "Simulação de cenários e escolha do regime, com registro do propósito negocial."),
  ("Recuperação de créditos de PIS e Cofins","Levantamento de créditos antes da extinção dessas contribuições em 2027.",
   "Ação para reconhecer e compensar créditos contestados pelo fisco.",
   "Pedido administrativo de restituição ou compensação, com planilhas e notas de suporte.")]),
 ("empresarial","trabalhista-empresarial","Trabalhista empresarial","Gestão do risco trabalhista da empresa, da prevenção ao contencioso.",[
  ("Auditoria de passivo trabalhista","Levantamento das ações e dos riscos trabalhistas da empresa, com classificação por probabilidade e impacto.",
   "Defesa nas ações já ajuizadas, com a estratégia definida a partir da classificação de risco.",
   "Priorização de acordos nos casos de maior risco e preparação do provisionamento com o contador."),
  ("Defesa em reclamações trabalhistas","Atuação da empresa em ações movidas por empregados ou terceirizados.",
   "Contestação, produção de provas, audiências e recursos.",
   "Acordo em audiência ou antes dela, quando a avaliação de risco recomenda."),
  ("Conformidade trabalhista, contratos de trabalho e terceirização","Revisão de contratos, jornadas, políticas internas e relações com terceirizados.",
   "Defesa em ações que questionam a terceirização ou a jornada, com a documentação já revisada.",
   "Ajuste de contratos e rotinas para reduzir o risco antes do conflito.")]),
 ("empresarial","assessoria-preventiva-e-due-diligence","Assessoria preventiva e due diligence","Verificação documental e legal antes da decisão e acompanhamento recorrente da empresa.",[
  ("Assessoria jurídica preventiva recorrente","Acompanhamento contínuo da empresa: consultas, revisão de contratos e alerta sobre mudanças na legislação.",
   "Se um conflito surge, a empresa já tem documentos e histórico organizados para a defesa ou a ação.",
   "Orientação antes de decisões sensíveis e negociação com clientes, fornecedores e sócios."),
  ("Mapa de riscos jurídicos por atividade","Matriz que pondera os riscos trabalhistas, tributários e contratuais de cada atividade da empresa, conferida à jurisprudência.",
   "Os riscos classificados como prováveis orientam as ações de defesa e eventual provisionamento.",
   "Os riscos prioritários orientam acordos, aditivos e ajustes de rotina."),
  ("Due diligence jurídica em aquisições e investimentos","Verificação documental e legal de empresa ou imóvel rural antes da compra, da entrada de sócio ou do investimento.",
   "Se um problema é encontrado depois do negócio, ação para resolver o vício ou cobrar a indenização prevista.",
   "Relatório de pontos de alerta que fundamenta o ajuste do preço e das garantias.")]),
 ("licitacoes","licitacoes-e-contratos-administrativos","Licitações e contratos administrativos",
  "Atuação pelo lado da empresa privada, com base nas Leis 14.133/2021 (regra geral) e 13.303/2016 (estatais).",[
  ("Análise de edital e habilitação","Conferência das exigências do edital e dos documentos da empresa antes da disputa.",
   "Mandado de segurança contra exigência ilegal ou inabilitação indevida, com pedido de urgência para suspender o certame.",
   "Pedido de esclarecimento e impugnação ao edital, com diálogo com o agente de contratação."),
  ("Recursos e contrarrazões na disputa","Defesa da proposta e questionamento de decisões sobre habilitação e julgamento.",
   "Mandado de segurança ou ação própria quando o recurso administrativo não corrige a ilegalidade.",
   "Recursos e contrarrazões dentro de prazos curtos, com argumentos técnicos ao órgão."),
  ("Monitoramento de editais","Acompanhamento de oportunidades do segmento e controle dos prazos.",
   "Se o edital tiver ilegalidade que prejudique a empresa, avalia-se a medida judicial cabível.",
   "Aviso dos editais de interesse, análise prévia e pedidos de esclarecimento."),
  ("Execução do contrato e reequilíbrio econômico-financeiro","Revisão de valores, prazos, aditivos e atrasos de pagamento.",
   "Ação de cobrança ou de revisão contratual quando o órgão não paga ou não reequilibra.",
   "Pedido administrativo de reequilíbrio e de pagamento, e negociação de aditivos."),
  ("Defesa em processo de aplicação de sanção","Defesa da empresa acusada de descumprir edital ou contrato.",
   "Mandado de segurança ou ação anulatória contra sanção aplicada sem respeito ao devido processo.",
   "Defesa no processo de responsabilização, com provas e atenuantes, e acordo para regularizar a falha."),
  ("Descumprimento por concorrente ou contratado","Quando outra empresa não cumpre o edital ou o contrato e isso prejudica o cliente.",
   "Ação para anular a contratação irregular ou impor o cumprimento, com pedido de liminar.",
   "Representação ao órgão contratante e aos órgãos de controle, pedindo apuração e aplicação das sanções.")]),
 ("pessoas-fisicas","previdenciario","Previdenciário","Benefícios do INSS, rurais e urbanos.",[
  ("Aposentadoria e planejamento","Análise do tempo de contribuição e da melhor forma de requerer o benefício.",
   "Ação contra o INSS quando o benefício é negado ou concedido a menor.",
   "Requerimento administrativo bem instruído e recurso ao órgão recursal do INSS."),
  ("Revisão de benefícios","Conferência do valor e das regras usadas no cálculo.",
   "Ação de revisão, com cálculo e prova dos períodos.",
   "Pedido administrativo de revisão, quando o caso permite."),
  ("Benefícios por incapacidade e BPC","Auxílio por incapacidade temporária ou permanente e benefício assistencial para pessoa com deficiência ou idoso de baixa renda.",
   "Ação contra o INSS quando o benefício é negado ou cessado, com perícia médica judicial.",
   "Requerimento administrativo com laudos e documentos médicos e recurso ao órgão recursal.")]),
 ("pessoas-fisicas","trabalhista","Trabalhista","Direitos do trabalhador ligados ao contrato de trabalho.",[
  ("Rescisão e verbas rescisórias","Conferência do que é devido ao fim do contrato.",
   "Reclamação trabalhista para cobrar verbas não pagas.",
   "Acordo na audiência de conciliação ou antes do processo."),
  ("Horas extras e outros direitos","Revisão de jornada, adicionais e benefícios.",
   "Reclamação trabalhista, com provas e cálculos.",
   "Acordo, com valores e prazo definidos por escrito."),
  ("Reconhecimento de vínculo e acidente de trabalho","Discussão da relação de emprego sem registro e dos direitos decorrentes de doença ou acidente ligados ao trabalho.",
   "Reclamação trabalhista pedindo o reconhecimento do vínculo, com documentos e testemunhas, e ação por danos decorrentes do acidente.",
   "Acordo, com valores, prazo e recolhimento das contribuições, quando as partes concordam.")]),
 ("pessoas-fisicas","consumidor-e-bancario","Consumidor e bancário","Cobranças, negativações e contratos de crédito.",[
  ("Cobranças indevidas e juros em contratos","Análise de contratos e cobranças que parecem fora do combinado.",
   "Ação revisional, declaratória de inexistência de débito ou de indenização, conforme o caso.",
   "Reclamação ao fornecedor ou ao Procon e renegociação do contrato."),
  ("Negativação indevida e danos morais","Inclusão do nome em cadastro de inadimplentes sem dívida, sem aviso prévio ou depois do pagamento.",
   "Ação para retirar o nome do cadastro, declarar a inexistência da dívida e pedir indenização.",
   "Reclamação à empresa e ao órgão de defesa do consumidor, com pedido de retirada imediata do apontamento."),
  ("Superendividamento e renegociação de dívidas","Organização das dívidas de consumo da pessoa física, preservando o mínimo existencial.",
   "Ação de repactuação de dívidas, com plano de pagamento aos credores, nos termos da lei do superendividamento.",
   "Audiência de conciliação com todos os credores para propor um plano único.")]),
 ("pessoas-fisicas","familia-e-sucessoes","Família e sucessões","Separação, pensão, inventário e planejamento patrimonial.",[
  ("Divórcio, pensão e guarda","Organização dos direitos e deveres após a separação.",
   "Ação de divórcio, alimentos ou guarda, quando não há acordo.",
   "Acordo entre as partes, com mediação, que pode ser feito em cartório quando a lei permite."),
  ("Inventário e planejamento sucessório","Partilha de bens e organização antecipada do patrimônio.",
   "Inventário judicial quando há conflito ou herdeiro incapaz.",
   "Partilha amigável e inventário em cartório, quando há consenso.")]),
 ("direito-digital","influenciadores-e-criadores","Influenciadores e criadores de conteúdo","Proteção jurídica de quem vive de produzir conteúdo e fechar parcerias com marcas.",[
  ("Contratos de publicidade e parcerias com marcas","Cláusulas sobre entregas, prazo, pagamento, exclusividade e uso da imagem.",
   "Ação de cobrança ou de resolução do contrato quando a marca não paga ou usa a imagem além do combinado.",
   "Revisão das cláusulas antes da assinatura e, em conflito, renegociação de prazo, valor ou fim da parceria."),
  ("Direito de imagem e proteção do conteúdo","Uso indevido de imagem, voz e conteúdo autoral por terceiros.",
   "Ação para fazer cessar o uso e pedir indenização, com pedido de liminar quando há urgência.",
   "Notificação ao infrator e à plataforma pedindo a retirada, ou acordo de licença com valor e prazo."),
  ("Suspensão de contas e remoção de conteúdo","Perda de acesso a perfis e retirada de publicações.",
   "Ação contra a plataforma, com pedido de liminar para restabelecer a conta ou remover conteúdo ilícito.",
   "Contestação interna na plataforma e notificação extrajudicial, reunindo as provas da conta e da regra aplicada."),
  ("Publicidade e conformidade da atividade","Regras de publicidade identificada e estrutura da atividade como pessoa jurídica.",
   "Defesa em ação do consumidor ou em procedimento sobre publicidade.",
   "Adequação dos posts e contratos às regras de publicidade, para prevenir o problema.")]),
 ("direito-digital","direito-digital","Direito digital","Conflitos que nascem na internet e em contratos online.",[
  ("Ofensas, perfis falsos e vazamento de dados","Conteúdo ofensivo, uso do nome por perfil falso e exposição de dados pessoais.",
   "Ação para remover o conteúdo, identificar o autor com dados fornecidos pela plataforma e pedir indenização.",
   "Notificação à plataforma e ao autor, podendo terminar em retratação e acordo."),
  ("Termos de uso, políticas e contratos de plataformas","Documentos jurídicos de sites, aplicativos e lojas virtuais.",
   "Defesa ou ação em conflitos com usuários e clientes que questionam as regras do serviço.",
   "Elaboração e revisão de termos de uso e política de privacidade, ajustados à atividade."),
  ("Golpes e fraudes digitais","Transferências e contratações feitas por golpe, clonagem de conta ou engenharia social.",
   "Ação contra a instituição ou o fraudador para o ressarcimento dos valores e a indenização, quando cabível.",
   "Contestação imediata à instituição financeira, com boletim de ocorrência e registro das provas.")]),
 ("direito-digital","provas-digitais","Provas digitais","Registro e uso de mensagens, publicações e arquivos como prova.",[
  ("Preservação de provas","Registro de páginas, publicações e conversas antes que sejam apagadas, por exemplo com ata notarial.",
   "Apresentação da prova no processo e, se há risco de perda, pedido de produção antecipada.",
   "Prova bem preservada dá base segura para notificar a outra parte e negociar."),
  ("Perícia digital e cadeia de custódia","Demonstração de que o arquivo é íntegro e de origem confiável.",
   "Indicação de assistente técnico, quesitos ao perito e contestação de prova digital sem origem confiável.",
   "Laudo técnico para fundamentar proposta ou resposta em tentativa de acordo.")]),
 ("direito-digital","auditoria-de-documentos-digitais","Auditoria de documentos digitais","Conferência de autenticidade e validade de documentos e assinaturas eletrônicas.",[
  ("Verificação de assinaturas e documentos digitais","Checagem do tipo de assinatura, do certificado, da integridade do arquivo e dos registros do documento, feita com profissional técnico independente.",
   "Pedido de perícia ou contestação de documento digital que se alega falso, ou defesa da sua validade.",
   "Relatório apresentado à outra parte para esclarecer a dúvida antes de um processo."),
  ("Fluxos de assinatura e guarda de contratos","Revisão de como a empresa assina e armazena contratos online.",
   "Defesa da validade de contrato assinado eletronicamente quando é questionado.",
   "Ajuste do fluxo e das cláusulas para reduzir risco de contestação futura.")]),
]

ENTREGAS = [
 ("Atendimento organizado por área","Cada demanda é encaminhada à área correspondente, com rotinas e controle de prazos próprios.",
  "Com o caso classificado desde o início, define-se se a via é judicial ou administrativa e quais prazos correm.",
  "Já na triagem verifica-se se há espaço para acordo antes de ajuizar."),
 ("Monitoramento de editais","Acompanhamento de licitações de interesse da empresa e análise prévia das exigências.",
  "Se o edital contiver ilegalidade, avalia-se a medida judicial dentro do prazo.",
  "Pedidos de esclarecimento e impugnação ao órgão, antes da sessão."),
 ("Modelos e rotinas padronizadas","Contratos, notificações e peças recorrentes a partir de modelos revisados e listas de conferência.",
  "Peças de uso frequente são adaptadas ao caso, o que reduz erro e atraso.",
  "Notificações e propostas de acordo seguem modelos já testados."),
 ("Mapa de riscos jurídicos para empresas","Organização das demandas da empresa por nível de risco, com critérios objetivos.",
  "Cada ação em curso recebe uma avaliação de risco que apoia a decisão de recorrer ou encerrar.",
  "Os casos de maior risco são priorizados para tentativa de acordo."),
 ("Relatório periódico ao cliente","Resumo dos processos, contratos e editais acompanhados, com próximos prazos.",
  "Mostra a fase de cada processo e o que vem a seguir.",
  "Registra propostas de acordo feitas e recebidas."),
 ("Conferência final e comunicação clara","Checklist de encerramento e resumos de uma página, com linhas do tempo, para explicar cada etapa.",
  "Antes de encerrar um processo, confere-se documentos, custas, prazos e pendências.",
  "Termos de acordo são revisados e explicados ao cliente antes da assinatura."),
]

# Menu do site (um único lugar). (arquivo, texto, trecho usado para marcar o link ativo)
NAV = [("index.html", "Início", "index.html"), ("areas-de-atuacao/index.html", "Áreas de Atuação", "areas-de-atuacao"),
       ("solucoes.html", "Soluções", "solucoes"), ("ferramentas/index.html", "Ferramentas", "ferramentas"),
       ("blog/index.html", "Blog", "blog"), ("contato.html", "Contato", "contato"),
       ("trabalhe-conosco.html", "Trabalhe conosco", "trabalhe", "rodape")]

# Cards da página inicial: (frente, cor, imagem dentro de /img/, título, texto, foco da imagem)
# Foco: onde cortar a foto no card (ex.: "center", "center 30%", "left center").
HOME_CARDS = [
 ("agronegocio", "primary", "blog_destaques/dinheiro_crescer_financas.jpg", "Agronegócio", "Regularização rural, crédito e contratos agrários, defesa ambiental e tributação rural.", "center"),
 ("empresarial", "secondary", "blog_destaques/franquia_contrato_negocios.jpg", "Empresarial", "Societário, contratos, cobrança, recuperação judicial, trabalhista, tributário e assessoria preventiva.", "center"),
 ("licitacoes", "success", "blog_destaques/franquia_contrato_negocios.jpg", "Licitações e contratos administrativos", "Acompanhamento de editais, recursos, execução contratual e defesa em sanções.", "center"),
 ("pessoas-fisicas", "info", "blog_destaques/aviso_previo_termino.jpg", "Pessoas físicas", "Previdenciário, trabalhista, consumidor e bancário, família e sucessões.", "center"),
 ("direito-digital", "warning", "direito digital.jpg", "Direito digital e influenciadores", "Contratos com marcas, imagem e conteúdo, provas digitais e auditoria de documentos digitais.", "center"),
]

# Seção "Quem somos / valores" da página inicial. Os textos e as citações são do escritório.
# Cada citação: (ícone Font Awesome, título, texto, autor, obra). Confira as citações com as edições indicadas.
SOBRE = dict(
 titulo="O escudo do cidadão diante do Estado.",
 subtitulo="O elo entre as intenções humanas e o justo.",
 intro="Desde os fundamentos clássicos do Direito, a advocacia existe para equilibrar relações desiguais e garantir que a voz do indivíduo seja ouvida com paridade e respeito. Nossa atuação honra esse princípio na prática: somos a linha de frente técnica e ética que protege os seus direitos diante das instituições. Mais do que atuar no conflito, entendemos que advogar é ouvir, organizar caminhos e construir soluções seguras — seja pela negociação, seja pela via judicial.",
 citacoes=[
  ("fa-feather-alt", "Sobre o advogado como escudo contra o arbítrio",
   "Ora, quando quer e onde quer que se cometa um atentado contra a ordem legal, o papel do advogado consiste em acudir ao direito ameaçado, ou ferido, e restaurá-lo, mediante a invocação das leis. [...] O advogado pouco vale nos tempos calmos; o seu grande papel é quando precisa arrostar o poder dos déspotas, apresentando perante os tribunais o caráter supremo dos povos livres.",
   "BARBOSA, Rui.", "O dever do advogado. Carta a Evaristo de Morais (out. 1911)."),
  ("fa-feather-alt", "Advogado como elo entre as intenções humanas e a Justiça",
   "Os advogados são as antenas sensíveis da justiça. São eles que recolhem da vida viva as dores, as paixões, os interesses, os conflitos humanos e os traduzem na linguagem fria e técnica do direito, preparando a matéria humana sobre a qual o juiz deverá depois imprimir o selo da lei.",
   "CALAMANDREI, Piero.", "Eles, os juízes, vistos por nós, os advogados. Tradução de Eduardo Brandão. São Paulo: Martins Fontes, 2000."),
  ("fa-feather-alt", "O intérprete do justo, acima da lei fria",
   "A força íntima do advogado não reside no conhecimento das leis — que todos devem conhecer —, mas na sua aptidão para sentir a justiça, discernir o reto do torto, interpretar as intenções humanas e dar forma jurídica ao anseio de equidade que brota da consciência.",
   "OSSORIO, Ángel.", "A alma da toga. Tradução de Rui Barbosa. São Paulo: Edipro, 2018."),
  ("fa-feather-alt", "Resistência diante da onipotência do Estado",
   "A advocacia não é profissão de covardes. O advogado é, por definição, o defensor intransigente da pessoa humana contra o arbítrio dos poderosos e a onipotência do Estado, fazendo da palavra e da lei o único escudo dos que nada mais têm a quem recorrer.",
   "SOBRAL PINTO, Heráclito Fontoura.", "Lições de liberdade. Belo Horizonte: Comunicação/UFMG, 1977."),
 ],
 final=dict(texto="Teu dever é lutar pelo Direito; mas no dia em que encontrares em conflito o Direito e a Justiça, luta pela Justiça.",
            autor="COUTURE, Eduardo Juan.", obra="Os mandamentos do advogado."),
 botao="Conheça as áreas de atuação",
)

# Página "Trabalhe conosco". Para usar um formulário, cole abaixo o link do Google Forms (o mesmo
# formato do formulário de contato: .../viewform?embedded=true). Vazio = mostra o envio por e-mail.
TRABALHE = dict(
 formulario="",
 email="maicon.adv.cunha@gmail.com",
 sem_formulario="Envie o currículo e uma breve apresentação para o e-mail abaixo.",
)

WA = "https://wa.me/5551995249234?text=Ol%C3%A1!%20Gostaria%20de%20falar%20com%20o%20escrit%C3%B3rio."
NOTA = ("Conteúdo informativo, sem promessa de resultado. Cada caso exige análise individual, "
        "e as providências descritas variam conforme os fatos e a lei aplicável.")

def head(title, desc):
    suf = " — Cunha Soluções Jurídicas"
    t = title if len(title) + len(suf) > 68 else title + suf
    d = desc if len(desc) <= 158 else desc[:155].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(t)}</title>
    <meta name="description" content="{html.escape(d)}">
    <link rel="shortcut icon" href="/cunha.adv/img/favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <link rel="stylesheet" href="/cunha.adv/css/style.css">
    <script src="/cunha.adv/js/main.js" defer></script>
</head>
<body>
    <div id="header-placeholder"></div>
    <main>
'''

FOOT = '''    </main>
    <div id="footer-placeholder"></div>
</body>
</html>
'''

def servico(n, o, j, neg):
    return f'''            <article class="servico">
                <h3>{html.escape(n)}</h3>
                <p>{html.escape(o)}</p>
                <div class="como-atua">
                    <p class="como-atua-titulo">Como o advogado atua</p>
                    <div class="como-atua-cols">
                        <div><h4>Na via judicial</h4><p>{html.escape(j)}</p></div>
                        <div><h4>Na negociação</h4><p>{html.escape(neg)}</p></div>
                    </div>
                </div>
            </article>
'''

def contato():
    return f'''            <div class="cta-area">
                <h2>Fale com o escritório</h2>
                <p>Conte brevemente a situação e receba orientação sobre os próximos passos.</p>
                <a href="{WA}" class="btn btn-primary" target="_blank" rel="noopener"><i class="fab fa-whatsapp"></i> Entrar em contato</a>
            </div>
'''

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(content)

def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    # páginas de área
    for fr, slug, nome, intro, servs in AREAS:
        body = f'''        <section class="pagina-area"><div class="container">
            <p class="voltar"><a href="/cunha.adv/areas-de-atuacao/#{fr}">&larr; {html.escape(FRENTES[fr][0])}</a></p>
            <h1>{html.escape(nome)}</h1>
            <p class="intro-area">{html.escape(intro)}</p>
'''
        body += "".join(servico(*s) for s in servs)
        body += f'            <p class="nota-info">{NOTA}</p>\n' + contato() + "        </div></section>\n"
        write(f"{root}/areas-de-atuacao/{slug}.html", head(nome, f"{nome}: {intro}") + body + FOOT)
    # grade de áreas
    g = '        <section class="pagina-area"><div class="container container-largo">\n            <h1>Áreas de atuação</h1>\n            <p class="intro-area">Escolha a área para ver os serviços e como o advogado atua na via judicial e na negociação.</p>\n'
    for fr, (fn, fi) in FRENTES.items():
        g += f'            <section class="frente" id="{fr}">\n                <h2>{html.escape(fn)}</h2>\n                <p>{html.escape(fi)}</p>\n                <ul class="areas-grid">\n'
        for f2, slug, nome, intro, _ in AREAS:
            if f2 == fr:
                g += f'                    <li><a href="/cunha.adv/areas-de-atuacao/{slug}.html"><strong>{html.escape(nome)}</strong><span>{html.escape(intro)}</span></a></li>\n'
        g += "                </ul>\n            </section>\n"
    g += "        </div></section>\n"
    write(f"{root}/areas-de-atuacao/index.html", head("Áreas de atuação", "Áreas de atuação do escritório: agronegócio, empresarial, licitações e pessoas físicas.") + g + FOOT)
    # entregas e soluções
    e = '''        <section class="pagina-area"><div class="container">
            <h1>Soluções</h1>
            <p class="intro-area">Como organizamos o atendimento, o acompanhamento e a comunicação com o cliente.</p>
'''
    e += "".join(servico(*s) for s in ENTREGAS)
    e += f'            <p class="nota-info">{NOTA}</p>\n' + contato() + "        </div></section>\n"
    write(f"{root}/solucoes.html", head("Soluções", "Como o escritório organiza atendimento, acompanhamento de prazos e comunicação com o cliente.") + e + FOOT)
    print("Geradas", len(AREAS) + 2, "páginas")

if __name__ == "__main__":
    main()
