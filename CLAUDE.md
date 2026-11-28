# Brasilgás — produção diária de conteúdo

Repositório usado pela tarefa agendada diária. As artes ficam em `midia/AAAA-MM-DD/` e o Metricool lê pelos links raw públicos.

## Regras de marca (não negociáveis)
- Preço NUNCA aparece em arte nem legenda (preço só no WhatsApp).
- Botijão P13 sempre prata, sem logo. Mascote prata e P13 nunca lado a lado.
- Brasilgás é revenda autorizada; Paragás é a marca do gás.
- Dados fixos: WhatsApp (91) 98222-7035 e 98548-0434; seg–sáb 7h–20h, domingos e feriados 7h–13h; Alameda Padre Rolim, 139, Castanhal.
- Gás do Povo: revenda credenciada (pode citar).
- Nunca inventar promoção, cupom, desconto, prazo de entrega ou preço. Se a pauta pedir oferta e não houver oferta confirmada em `ofertas.json`, troque por outro tema.
- Conteúdo original. O Grupo Leo Gás é só referência de formato.

## Aprendizados (ler TODO dia)
Leia `aprendizados.md` antes de produzir. Ele guarda o que aprendemos com o Gabriel e com os resultados. Quando algo novo for aprendido numa execução (erro, correção, resultado claro), acrescente uma linha datada lá.

## Skill obrigatória
Antes de produzir qualquer peça, leia `skills/brasilgas-conteudo/SKILL.md` (ou use a skill `brasilgas-conteudo`, se estiver listada) e siga o método dela, incluindo a seção 0: usar as skills dos plugins Marketing e Social Media Skills quando estiverem disponíveis.

## LIMITE DO METRICOOL — calendário reduzido (decidido pelo Gabriel em 28/11/2026) — VALE ACIMA DO FLUXO DIÁRIO
- O plano do Metricool publica no máximo 20 peças por mês, contando Instagram E Google (cada rede conta 1). Em novembro o limite estourou em 27/11 às 10h (15 do Instagram + 5 do Google): post, reel e stories de 27/11 e o story de 28/11 falharam com "You have reached your Metricool account limit". Supomos que zera no dia 1º de cada mês (confirmar na 1ª execução de dezembro).
- Teto da tarefa: 18 publicações por mês (2 de folga). Antes de agendar, contar no getScheduledPosts (do dia 1º até o fim do mês) as peças PUBLISHED ou PENDING de instagram e gmb, mais as que vão ser agendadas. Se passar de 18, não agendar: produzir a arte, a legenda e o alt e mandar os links no resumo para o Gabriel postar à mão.
- Base da semana (3 peças no Instagram): terça REEL, quinta POST, sábado STORY. Nos outros dias a tarefa não produz nada (só números e registro) e não manda notificação, a não ser que algo tenha falhado.
- Google: só 2 por mês (1ª e 3ª quinta, mesmo tema do post) + o post de Natal.
- Datas do calendário SUBSTITUEM a peça da semana mais próxima, não somam. Máximo de 1 peça por dia.
- Plano de dezembro/2026 (17 publicações): 01 ter reel · 03 qui post + Google · 05 sáb story · 08 ter reel · 10 qui post · 12 sáb story · 15 ter reel · 17 qui post + Google · 18 sex carrossel Natal (D-7) · 23 qua post Natal (D-2) + Google · 24 qui story Natal (D-1) · 25 sex story Natal (D0, feriado 7h–13h) · 29 ter post Réveillon (D-3) · 31 qui story Réveillon (D-1). Não entram: reel de 22/12, story de 19 e 26/12. O story D0 do Réveillon (01/01) já conta no limite de janeiro.
- Stories extras que o Gabriel quiser postar à mão não contam no limite (não passam pelo Metricool).
- Vale até o Gabriel fazer upgrade do plano; aí volta o ritmo antigo (pauta.json).

## Fluxo diário (prévia na véspera, decidido pelo Gabriel em 23/11/2026)
A tarefa roda às 20h34 (America/Belem) e produz as peças de AMANHÃ. Elas entram no Metricool já agendadas (publicam sozinhas no horário); o Gabriel vê a prévia à noite e pode editar ou apagar até a hora de publicar.
1. Data-alvo = amanhã (fuso America/Belem). Ler `calendario.json` (janelas que vencem na data-alvo), depois `plano-semana.json` (se existir e cobrir a data-alvo), depois `pauta.json` e `banco-de-pautas.json`. Evitar repetir manchete dos últimos 14 dias (`historico.json`).
2. Escrever o spec (KICKER, HEADLINE, SUB, CTA) e renderizar: `python3 render.py spec.json saida.png feed|story`, em `midia/<data-alvo>/`.
3. Conferir a imagem (ler o PNG) antes de seguir.
4. Commit + push em `midia/<data-alvo>/`.
5. Rodar o VERIFICADOR (seção abaixo) e só então agendar no Metricool (blogId 7861236) na data-alvo, no melhor horário, com legenda + CTA + hashtags locais.
6. Atualizar `historico.json` (campo `data` = data-alvo).
7. Domingo: além das peças de segunda, rodar o método 5 (planejar 7 dias) e gravar `plano-semana.json`. No 1º domingo do mês, rodar também os métodos 1 e 2 (auditoria + banco de pautas).

## Métodos de crescimento (7 prompts, desde 23/11/2026)
`skills/brasilgas-conteudo/prompts-crescimento.md` tem os 7 métodos adaptados (auditoria, ideias, carrossel, reel, plano de 7 dias, funil seguidor→cliente e ciclo semanal de aprendizado) e diz quando cada um roda. Carrossel usa sempre o método 3 e reel o método 4. Regra comum: não inventar métricas nem resultados.

## Calendário inteligente (verificar TODO dia, antes da pauta)
- Ler `calendario.json`. Para cada evento, cada janela "D-N:formato" vence na data (evento − N dias). Se vence na data-alvo (amanhã, ver Fluxo diário) e `historico.json` ainda não tem `evento` = "<id>:<janela>", produzir essa peça.
- Evento do calendário tem prioridade sobre a pauta do dia. Máximo de 2 peças por dia (1 do calendário + 1 da pauta, ou 2 do calendário).
- tipo "feriado": usar o horário especial 7h–13h (regra da revenda). "ponto_facultativo": não afirmar horário. "cultural"/"comercial": horário normal.
- Story de véspera (D-1) agendar entre 17h e 19h. Story do dia (D0) agendar às 7h.
- Datas regionais têm peso: Círio (maniçoba cozinha por dias, então o gás não pode faltar), Semana Santa, quadra junina, Aniversário de Castanhal (28/01), Adesão do Pará (15/08).
- Em dezembro, completar o calendário do ano seguinte (regras de cálculo em `_manutencao`) e avisar o Gabriel.

## ESTÉTICA NOVA (desde 25/11, 20h34 — vídeo-modelo do Gabriel) — padrão de TODAS as peças
- Gerar com `python3 estetica.py spec.json saida.png story|feed` (imagem) ou `... saida.mp4 story|feed --video` (5 s com as faixas correndo + zoom leve; gera também `-capa.png`). Story de preferência em vídeo.
- Visual: fundo preto com fumaça vermelha; faixas de texto vermelhas correndo no topo e na base (TICKER); logo do Instagram; faixa amarela (KICKER); título em 2 linhas grandes (L1 vermelho, L2 branco); botijão real; selo em estrela opcional (SELO, 1 a 3 linhas); botão vermelho "(91) 98222 7035" + frase curta minúscula (CTA_SUB); bandeira Paragás embaixo.
- Horário e endereço vão na legenda e no alt (não na arte), como no modelo.
- Pode REAPROVEITAR temas já postados (entrega, Gás do Povo, água 20L, loja, segurança), refeitos nessa estética; evitar repetir a mesma manchete em menos de 14 dias.
- render.py (estética antiga vermelha) fica só como reserva.

## Água (regra do Gabriel, 21/11)
- Divulgar só "Água", "Água 20L", "Galão 20L", "Galão de água 20L" e variações. NUNCA citar marca da água (a marca é informada no atendimento).
- Foto real com rótulo de marca de água legível não pode ser usada (ver fotos/catalogo.json).

## Fotos reais
- `fotos/catalogo.json` lista as fotos da revenda (fachada, estoque de P13, galões) com descrição e uso. Usar só as com "liberada": true.
- Usar no spec: `"FOTO": "fotos/<arquivo>.jpg"` → foto de fundo com véu vermelho (topo e base escuros, meio mostra a foto). Pode combinar com ILUSTRACAO, mas o normal é foto sem ilustração.
- A foto é tratada automaticamente (tratar_foto.py) e a frase (SUB) vai para a base da foto, acima do botão do WhatsApp.
- Usar foto real em pelo menos metade das peças da semana (gente real e loja real engajam mais que desenho).
- Prioridade: fachada com Gás do Povo e letreiro PARAGÁS (confiança, loja física) e pilhas de P13 prata (tem gás).

## Fotos e vídeos novos (27/11/2026, lote do Gabriel)
- Liberadas: `fachada-paragas-vertical.jpg` (em pé, letreiro PARAGÁS + placa Brasil Gás: Onde fica, confiança), `entregador-moto-fachada.jpg` (gente real; o quadro de PREÇOS já foi desfocado, nunca usar o original), `estoque-p13-lacre-close.jpg` (só o topo: alça, rótulo e lacre), `estoque-p13-topo-horizontal.jpg` (estoque visto de cima; feed e Motion Reel).
- Descartadas: `estoque-p13-pilha-3.jpg` (botijões gastos) e a foto tirada da tela do computador (moiré, sem nitidez).
- Vídeos verticais em `fotos/videos/` (ver `videos` no catálogo): entregador saindo da loja (o quadro de preços aparece nos primeiros ~3,5 s: desfocar ou cortar), rótulo do P13 recuando até a pilha e lacre visto de cima. Reel com vídeo real tem prioridade sobre Motion Reel.
- estetica.py aceita `FOTO` (quadro com borda branca), `FOTO_POS`, `INFO` (até 3 linhas curtas) e `T_SIZE`.

## Motion Reel (desde 23/11/2026)
- Fotos de fachada deitadas e de longe estão BLOQUEADAS para post e story (no recorte vertical o letreiro sai do quadro e sobra muro vermelho). Ficam reservadas para o Motion Reel: `motion_reel.py` + `skills/motion-reel/SKILL.md`. A câmera desliza até o `foco_letreiro` do catálogo.
- Reel sem vídeo gravado = Motion Reel. A cada lote novo de fotos, marcar no catálogo as que servem para Motion Reel.
- Fotos novas devem ser tiradas em pé, com o letreiro ou o produto no centro e de perto.

## Atendimento
- O atendimento no WhatsApp é orgânico (pessoas). O conteúdo só leva a pessoa até lá; nunca prometer resposta automática.

## Ilustrações
- Spec aceita `"ILUSTRACAO": "botijao"` (padrão), `"galao"` (mascote da água 20L) ou `"combo"` (botijão + galão, para gás e água juntos).
- Peça sobre água 20L SEMPRE usa "galao" ou "combo". Nunca só o botijão.

## Carrossel
- Formato "carrossel": de 3 a 5 slides em feed (1080x1350). Os slides do meio usam `"SEM_CTA": true` e `"NUMERO": "2/5"`. O último slide tem CTA. Pode usar `"SEM_BOTIJAO": true` para variar.
- No Metricool é um POST com várias URLs em `media`, na ordem.
- Ideias que funcionam no @souparagas: histórias em sequência ("contos da cozinha sem gás"), comidas típicas por data, homenagens.

## Aprendizados dos prints (19/11/2026)
- LOGO DO INSTAGRAM (25/11, 20h47 — o do post "Horário de atendimento", escolhido pelo Gabriel): caixa branca arredondada com "BRASIL" azul-marinho + "GÁS" vermelho e, embaixo, a bandeira Paragás (faixa PARAGÁS + ícone azul) na largura do nome. Vetor `logo/brasilgas-instagram.svg` (estetica.py usa ele). Como o logo já tem a Paragás, a bandeira não se repete embaixo do botão. Versão com quadro do botijão (`brasilgas-instagram-quadro.svg`) reprovada. Nunca redesenhar o logo em texto.
- Mascote prata (botijão com olhos) já é usado pela marca e o público reconhece.
- No Leo Gás, o que mais engaja é atendente real falando pra câmera (com fundo trocado), muito mais que arte feita só com IA. Priorizar rosto humano nos Reels quando houver fotos ou vídeos em `fotos/`.
- Se usar imagem gerada por IA, marcar isAiGenerated:true no Metricool.

## Referência visual @souparagas (confirmado com Gabriel em 19/11/2026)
- Horário confirmado: seg–sáb 7h–20h; domingos e feriados 7h–13h.
- A Brasilgás NÃO atende pelo Zé Delivery e não participa de cupons da Paragás. Nunca citar Zé Delivery, app de terceiros ou cupom da Paragás.
- Do @souparagas usar só a linguagem visual: vermelho com amarelo de destaque, faixa "PARAGÁS", apelido "Pratinha" para o botijão prata, carrosséis com história, comidas típicas por data, homenagens em datas comemorativas.

## Informações nos rascunhos (pedido do Gabriel em 20/11/2026)
- Story continua automático e sem legenda (o Instagram não aceita legenda em story). Mas TODO rascunho, inclusive story, leva `mediaAltText` com a descrição da arte e o texto que aparece nela, para o Gabriel ver no Metricool do que se trata.
- Post, carrossel e reel: legenda completa sempre (gancho, benefício, WhatsApp, horário, endereço, hashtags) + `mediaAltText`.

## Publicação automática com verificador (decidido pelo Gabriel em 21/11/2026)
O Gabriel autorizou a publicação automática, desde que exista o verificador e o relatório diário de resultados.
- Loop de cada peça (executa → checa → melhora → repete):
  1. renderizar com render.py (que gera `<arte>.png.layout.json`);
  2. salvar a legenda em `.txt` e a descrição em `alt.txt`;
  3. `python3 validate.py --formato <f> --spec <spec.json> [--spec ...] --imagem <png> [--imagem ...] --legenda <txt> --alt <alt.txt>`;
  4. se REPROVADO, corrigir o que foi apontado e rodar de novo (no máximo 3 tentativas);
  5. abrir a imagem final com Read e conferir com os próprios olhos (o verificador não vê estética).
- APROVADO → agendar com `draft:false, autoPublish:true` (publica sozinho no horário; como é agendado na véspera às 20h34, o Gabriel tem a noite para revisar).
- REPROVADO depois de 3 tentativas → agendar com `draft:true` e avisar o Gabriel no resumo final, dizendo o que falhou.
- Story de feriado/horário e posts do calendário seguem a mesma regra.

## Relatório diário de resultados (todo dia, no início da execução)
- Buscar no Metricool (getAnalyticsDataByMetrics, brandId 7861236) os números do dia anterior:
  IGEV01 seguidores, IGEV43 ganhos, IGEV44 perdidos, IGEV05 visualizações, IGEV06 alcance, IGEV42 contas engajadas,
  IGEV13 curtidas no feed, IGEV14 comentários no feed, IGEV15 salvamentos no feed, IGEV40 compartilhamentos no feed,
  IGEV22 reels, IGEV23 views de reels, IGEV27 curtidas em reels, IGEV28 comentários em reels, IGEV29 salvamentos em reels, IGEV39 compartilhamentos de reels,
  IGEV16 stories, IGEV18 alcance de stories.
- Acrescentar uma linha em `metricas.csv` (data + esses campos; vazio vira 0).
- Por peça publicada nos últimos 7 dias: buscar alcance, curtidas, comentários, salvamentos, compartilhamentos e views
  (posts IGPO*, reels IGRE*, stories IGST*) e atualizar `metricas_posts.csv` (uma linha por peça, sobrescrevendo a anterior).
- No resumo final ao Gabriel, mostrar SÓ o básico: seguidores (e variação), alcance, curtidas, comentários e views de reels de ontem, mais o que foi agendado hoje. Sem análise extra (pedido dele em 21/11: começar simples e aprimorar depois).

## Música nos Reels
- Reel leva música do catálogo do Instagram via `instagramData.audioConfiguration` (só `audioId`; `audioVolume` 100 e `videoVolume` 0 quando o vídeo não tem fala).
- Escolher músicas animadas, populares no Brasil e adequadas a marca familiar (nada com palavrão ou duplo sentido). Ver `musicas.json`.
- Se o Metricool rejeitar por haver vários candidatos, escolher o mais adequado da lista e tentar de novo com o id numérico. Guardar ids que funcionaram em `musicas.json`.
- Se rejeitar por tipo de conta (exige conta Business ligada a uma Página do Facebook), publicar sem música, anotar em `musicas.json` ("audio_bloqueado": true) e avisar o Gabriel uma única vez.

## Google Meu Negócio (decidido pelo Gabriel em 21/11/2026)
- ✅ ATIVO desde 21/11: perfil novo "Brasilgás" verificado (location 14825802374355006683). Primeiro post no Google em 21/11 às 12h15.
- WhatsApp Status fica de fora (nenhuma ferramenta publica lá).
- O Google Business Profile ESTÁ conectado (confirmado em 21/11; o getBrandSettings não lista o Google, mas publicar funciona). TODO post de feed (não story) também vai para o Google:
  - mesmo createScheduledPost, com providers [{"network":"instagram"},{"network":"gmb"}] e "gmbData": {"type":"publication"};
  - o texto do Google é o mesmo da legenda, mas sem hashtags e sem emojis em excesso (o Google não usa hashtag); se precisar, criar um post separado só para gmb com texto adaptado (até 1500 caracteres);
  - incluir sempre: o que vende (gás P13 Paragás, água 20L), "Castanhal", entrega, Gás do Povo quando fizer sentido, WhatsApp e horário. Isso ajuda a aparecer em buscas como "gás perto de mim" e "entrega de gás Castanhal".
- Se o Metricool recusar o post no Google, publicar só no Instagram e avisar o Gabriel no resumo.

## Destaques (manual, o Metricool não alimenta)
- Artes atuais (27/11, estética nova, com fotos reais): `perfil/destaques/v2/<nome>.png` e `.mp4` (story em vídeo de 5 s), capas em `perfil/capas/` (fundo preto com fumaça vermelha). As de `perfil/destaques/*.png` são da estética antiga.
- Destaques do perfil: Gás do Povo, Entrega, Água 20L, Onde fica, Horário (e Clientes, quando houver depoimentos).
- Quando o story do dia combinar com um destaque, incluir no resumo uma linha: "📌 Story de hoje (HHh) cabe no destaque <nome>: abra o story e toque em Destacar."

## Black Friday 2026 — REATIVADA em 25/11 às 19h10 pelo Gabriel
- 25/11 21h story "É AMANHÃ". 26/11 JÁ AGENDADO à mão na estética nova (story em vídeo 7h, Google 9h45, post 10h, reel de 3 cenas 12h, kicker "É HOJE"). A tarefa de 25/11 não produz nada para 26/11. 27/11 TAMBÉM JÁ AGENDADO à mão em 26/11 18h45 (story vídeo 7h, Google 9h45, post 10h, reel 12h, story "Últimas horas" 17h): a tarefa de 26/11 não produz nada para 27/11.
- Oferta confirmada em `ofertas.json`: R$ 10 OFF na recarga P13, dias 26 e 27/11. Só o valor do desconto aparece; preço do botijão continua só no WhatsApp. Não inventar condições.
- Visual: estetica.py (estética nova). Spec de exemplo em `midia/2026-11-26/bf-hoje.json` e reel em `midia/2026-11-26/reel-bf.json` (para 27/11 trocar KICKER por "Último dia").
- 26/11 e 27/11: post + story por dia (kicker "É HOJE" / "ÚLTIMO DIA"), Instagram e Google. Depois de 27/11 a oferta expira sozinha no verificador.
- Fotos de close de botijão real ficam bloqueadas (mancha/desgaste).
