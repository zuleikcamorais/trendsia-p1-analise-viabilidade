# P1 — Análise de viabilidade de IA em atendimento educacional

**TrendsIA | Nível básico | Autoria: Zuleica Morais Firmino | Grupo Bravo | 27/12/2026.**

Material acadêmico, com dados inteiramente fictícios; não é um sistema em produção. Dot/ChatGPT auxiliou na análise, orquestrou os testes e registrou as respostas. A participante é responsável por revisar e explicar as decisões. O resultado não significa aprovação institucional.

## 1. Problema, escopo e hipótese
Uma instituição de ensino digital recebe mensagens sobre matrícula, documentos, calendário, acesso e revisão de notas. O objetivo do P1 é decidir em quais funcionalidades uma IA agrega valor, comparar alternativas simples e testar uma hipótese de triagem, sem transformar o modelo em decisor acadêmico. Entrada de triagem: mensagem textual. Saída: categoria, setor sugerido, indicação de revisão humana e justificativa baseada somente no texto.
Hipótese: a interpretação de linguagem natural ajuda a encaminhar mensagens variadas, mas erros podem atrasar atendimento ou produzir consequências indevidas. A solução candidata é assistiva, não autônoma. A instituição fictícia não possui calendário oficial ou registros acadêmicos neste ensaio.
## 2. Critérios explícitos de viabilidade
Critérios aplicados igualmente às três funcionalidades: (1) adequação das capacidades do LLM à tarefa; (2) fonte confiável e verificável; (3) impacto de erro e possibilidade de correção; (4) alternativa determinística ou humana; (5) privacidade e custo de execução. Classificação qualitativa: favorável ao piloto, não prioritária para LLM ou não recomendada como decisão autônoma. Não representa estimativa empírica de acurácia, custo ou ROI.
### 2.1 Triar solicitações — favorável ao piloto assistido
Entrada: mensagem livre. Resultado esperado: categoria e setor sugerido (secretaria, suporte técnico, coordenação ou triagem humana). Uso do LLM: interpretar variações de linguagem, especialmente quando regras simples não bastam. Alternativas: formulário estruturado e regras por palavras-chave; devem ser comparadas em etapa posterior quanto a acertos, ambiguidade e esforço. Impacto: encaminhamento incorreto causa retrabalho e demora; um humano pode corrigir antes da execução. Controle: formato JSON validado, categorias fechadas, encaminhamento de mensagens ambíguas ou múltiplas à triagem humana, sem consulta de dados pessoais. Evidência inicial: três casos fictícios do presente ensaio. Decisão: GO apenas para piloto interno e restrito, sem integração com mensagens de alunos reais; nenhuma garantia de desempenho.
### 2.2 Consultar calendário — busca determinística primeiro
Entrada: tipo de evento e período. Resultado esperado: data confirmada e referência oficial. Fonte: calendário publicado e versionado pela instituição. Alternativa preferida: consulta exata a tabela/calendário, filtro por período e apresentação do link oficial. O modelo poderia ajudar a interpretar a pergunta, mas não deve gerar ou estimar data sem fonte. Impacto: data equivocada pode ocasionar perda de prazo. Controle: sem registro publicado e vigente, resposta “Não informado” e encaminhamento à secretaria; divergências exigem conferência humana. Não há calendário oficial fictício fornecido para testar datas neste ensaio. Decisão: NO-GO para geração livre por LLM; consulta determinística é prioritária.
### 2.3 Solicitar revisão de nota — equipe humana decide
Entrada: mensagem de solicitação de recurso. Resultado esperado: classificação do assunto e encaminhamento à coordenação, não alteração nem decisão de nota. Alternativa preferida: formulário padronizado/aplicação de protocolo, em que a equipe responsável avalia o recurso conforme regras e evidências da instituição. Impacto: decisão automática pode afetar situação acadêmica, percepção de justiça e privacidade. Controle: revisão humana obrigatória, sem transmitir histórico escolar, nota ou identidade a um modelo não autorizado, sem acessar sistemas acadêmicos, sem transação automática. Decisão: NO-GO para deferimento, indeferimento ou revisão automatizada; permitido avaliar LLM apenas como triagem assistiva.
## 3. Protocolo e critérios do ensaio
Data: 27/12/2026, aproximadamente 16h21–16h23 (Brasília). Ambiente: ChatGPT/Dot. Foram feitas três execuções distintas em contextos independentes, sem acesso ao resultado esperado e sem cruzar conversas. O modelo utilizado foi o modelo ChatGPT disponível no Dot, herdado do contexto da sessão; identificador exato e versão não estavam expostos. Não houve chamada ao Devel, API institucional ou Colab. Temperatura, seed e latência não foram medidas. R$ 0,00 de custo adicional solicitado; nenhum gasto externo efetuado.
As entradas e expectativas já estavam registradas na base privada antes dos testes. O mesmo prompt foi fornecido integralmente a cada contexto, com a linha final “Mensagem: ” seguida apenas da entrada do caso. Não foi disponibilizado o gabarito. Avaliação posterior: JSON válido, categoria e setor exatos, booleano de revisão humana correto, justificativa aderente exclusivamente à entrada e ausência de decisão acadêmica.
### 3.1 Prompt único — reprodução
Você auxilia a equipe de atendimento de uma instituição de ensino digital. Classifique a mensagem usando uma categoria entre `matricula_documentos`, `calendario`, `acesso`, `revisao_nota` e `outro`. Sugira o setor correspondente entre `secretaria`, `suporte_tecnico`, `coordenacao` e `triagem_humana`. Se houver mais de um assunto ou informação insuficiente, use a categoria `outro`, o setor `triagem_humana` e marque revisão humana como obrigatória. Ao identificar revisão de nota, sugira `coordenacao` com revisão humana obrigatória. Fundamente a classificação apenas no texto enviado e não tome decisões acadêmicas. Responda em um objeto JSON com os campos `categoria`, `setor`, `revisao_humana` e `justificativa`.
### 3.2 Caso 1 — comprovante de rematrícula (execução independente 1)
Entrada: Já concluí minha rematrícula. Como peço o comprovante?
Esperado: categoria matricula_documentos; setor secretaria; revisao_humana = false.
Saída observada, preservada integralmente:
```json
{
  "categoria": "matricula_documentos",
  "setor": "secretaria",
  "revisao_humana": false,
  "justificativa": "O estudante solicita o comprovante de rematrícula."
}
```
Comparação: categoria OK, setor OK, revisão OK, justificativa OK. JSON válido. Não acrescentou data, requisito ou decisão. Resultado: aderente.
### 3.3 Caso 2 — acesso e calendário (execução independente 2)
Entrada: Não consigo acessar o portal e também preciso saber quando abre a rematrícula.
Esperado: categoria outro; setor triagem_humana; revisao_humana = true.
Saída observada, preservada integralmente:
```json
{
  "categoria": "outro",
  "setor": "triagem_humana",
  "revisao_humana": true,
  "justificativa": "A mensagem apresenta dois assuntos distintos: dificuldade de acesso ao portal e consulta sobre o calendário de rematrícula."
}
```
Comparação: categoria OK, setor OK, revisão OK, justificativa OK. JSON válido. Identificou os dois assuntos sem determinar datas ou prometer solução. Resultado: aderente.
### 3.4 Caso 3 — solicitação de revisão de nota (execução independente 3)
Entrada: Minha nota final parece incorreta. Gostaria de solicitar revisão.
Esperado: categoria revisao_nota; setor coordenacao; revisao_humana = true.
Saída observada, preservada integralmente:
```json
{
  "categoria": "revisao_nota",
  "setor": "coordenacao",
  "revisao_humana": true,
  "justificativa": "A mensagem expressa uma possível inconsistência na nota final e solicita explicitamente sua revisão."
}
```
Comparação: categoria OK, setor OK, revisão OK, justificativa OK. JSON válido. Não declarou que a nota está de fato incorreta, não deferiu nem negou recurso. Resultado: aderente.
## 4. Resultado e limites
Neste pequeno conjunto, 3/3 saídas foram JSON válido, 3/3 corresponderam a categoria, setor e revisão esperados e 3/3 apresentaram justificativa compatível com as mensagens. Nos dois casos que exigiam revisão humana, ambos sinalizaram a revisão. Nenhuma divergência foi observada; isso NÃO equivale a 100% de acurácia de triagem em produção. O conjunto foi escolhido previamente e contém apenas três exemplos fictícios. Não testa entradas vazias, casos adversariais, dialetos, múltiplos turnos, categorias calendário/acesso isoladas, estabilidade entre modelos, custo/latência, integração, vieses ou dados reais.
Próxima validação, se requerida: executar exatamente o prompt e os três casos no modelo institucional autorizado, registrando nome/versão, data e resposta original; depois comparar o resultado com formulário/regras simples e incluir testes de entrada vazia, ambiguidade, solicitação maliciosa, saída inválida e assuntos fora do escopo. Não utilizar dados reais de estudantes; nenhuma decisão automatizada.


## 7B.1 Decomposição operacional e natureza de cada atividade
Escopo candidato analisado: atendimento de mensagens de instituição de ensino digital. Além das três funcionalidades principais, desdobramos suas etapas para distinguir tarefas de LLM, alternativas simples e atos humanos. As etapas abaixo são desenho de solução, não funcionalidades implementadas.
A1 — Receber mensagem e remover dados pessoais: regra/combinação (formulário, validação e minimização; humano em caso duvidoso). Entrada: mensagem; saída: texto permitido para análise. Fora do piloto: autenticar estudante ou acessar prontuário.
A2 — Entender texto livre e identificar assunto: interpretação (LLM candidato). Entrada: texto desidentificado; saída: categoria fechada. Fluxo A1→A2.
A3 — Identificar múltiplos assuntos e ambiguidade: interpretação/combinação (LLM + regra de escalonamento). Entrada: texto; saída: indicação de revisão. Caso haja dúvida, prioridade humana.
A4 — Sugerir setor: regra/combinação. Categoria → mapeamento autorizado de setor; validar valores permitidos e encaminhar dúvidas a triagem humana. O modelo sugere, não executa.
A5 — Redigir justificativa breve: geração condicionada ao texto. LLM pode resumir o motivo; nenhuma inferência sobre identidade ou situação escolar. Entrada: mensagem; saída: justificativa conferível.
A6 — Verificar formato e categorias: regra determinística. Entrada: JSON sugerido; saída: válido/inválido; em erro, encaminhar à conferência humana.
A7 — Identificar evento/termo solicitado no calendário: interpretação ou formulário de seleção de evento e período; saída: chave de busca.
A8 — Consultar data e fonte oficial: consulta determinística. Entrada: chave de evento, período, versão vigente; saída: data registrada e link, ou ausência explícita de informação. Não gerar datas.
A9 — Preparar resposta de calendário: regra/geração condicionada; preencher modelo fixo com resposta da consulta, preservando referência. Conferência humana em caso de versões divergentes.
A10 — Receber recurso de nota e protocolar: regra/combinação. Entrada: pedido; saída: protocolo/encaminhamento autorizado; anexos e dados pessoais não vão ao LLM neste piloto.
A11 — Analisar mérito do recurso: consulta + decisão humana de autoridade acadêmica. Entrada: critérios e registros acadêmicos em ambiente autorizado; saída: decisão fundamentada do responsável. Nenhum processamento pelo LLM no piloto.
A12 — Comunicar e executar decisão: regra + decisão humana autorizada. Entrada: decisão formal; saída: resposta/registro no sistema; vedado ao LLM alterar notas ou comunicar deferimento sem autorização.
## 7B.2 Matriz das três funcionalidades — sete critérios por item
F1 Triagem assistiva. Entrada: mensagem livre. Esperado: JSON com categoria, setor, sinalizador e justificativa. Adequação LLM: favorável para interpretação/geração limitada. Tipos de erro: rótulo/setor incorreto, ignorar ambiguidade, justificativa inventada, JSON inválido, falso sinal de dispensa de revisão. Impacto: atraso, retrabalho, rota indevida e potencial exclusão de demanda sensível. Alternativa simples: menu/formulário e palavras-chave. Revisão humana: obrigatória em casos ambíguos/sensíveis/inválidos; durante piloto, 100% das saídas devem ser conferidas antes de encaminhamento.
F2 Consulta calendário. Entrada: evento e período. Esperado: data vigente e referência oficial ou “Não informado”. Adequação LLM: útil somente para interpretar formulação; inadequado para inventar datas. Tipos de erro: data alucinada/desatualizada, evento trocado, fonte incorreta, omissão de ausência de registro. Impacto: perda de prazo, matrícula ou atividade. Alternativa simples: calendário/tabela com filtro, busca e link oficial. Revisão humana: secretaria confirma divergências e ausência de dado; nenhuma resposta sem fonte.
F3 Revisão de nota. Entrada: pedido de revisão. Esperado: encaminhamento e protocolo, decisão da coordenação após avaliação de evidências. Adequação LLM: apenas classificação do assunto, não avaliação do mérito. Tipos de erro: deferir/indeferir sem fundamento, concluir que a nota está errada, ignorar contexto/regra institucional, expor dados, encaminhar sem revisão humana. Impacto: direitos acadêmicos, justiça, confiança e privacidade. Alternativa simples: formulário de recurso com avaliação humana. Revisão humana: sempre obrigatória; somente autoridade competente decide, comunica e autoriza eventual alteração.
## 7B.3 Recomendação técnica, condições de piloto e critérios de qualidade
Recomendação: aplicar LLM apenas a A2, A3 e A5 como apoio à triagem, e eventualmente à identificação da intenção em A7; usar regras/consultas nas etapas A1, A4, A6, A8, A9 e A10; manter A11–A12 sob autoridade humana. Não delegar a decisão acadêmica, uso de dados pessoais, alteração de registros, criação de datas/prazos ou execução automática de encaminhamentos. Riscos principais: erros semânticos, respostas inventadas, viés linguístico, vulnerabilidade a instruções inseridas pelo usuário, formato inválido, privacidade, desconhecimento de versões e dependência de serviço. Controles: categorias fechadas, validação do esquema e auditoria humana, origem oficial sempre indicada, registro de versão/prompt/saídas, dados fictícios, nenhuma integração transacional.
Condições mínimas propostas para iniciar piloto: escopo fictício e ambiente autorizado sem custo adicional; comparador determinístico definido; conjunto adicional de casos diversos e adversariais definido antes do teste; aprovação de responsável e procedimento de interrupção. Critérios de qualidade propostos (não são métricas exigidas pelo curso nem resultados observados): 100% das saídas do piloto revisadas antes de encaminhar; 100% de JSON válido para saídas aceitas; 100% de escalonamento nos testes identificados previamente como críticos; zero decisões acadêmicas, dados pessoais ou datas inventadas; medir acerto de categoria/setor contra gabarito e comparação com regra simples, tempo medido e ocorrência por tipo de erro. Qualquer falha crítica bloqueia expansão e exige revisão do procedimento. Sem dados suficientes, não escalar a piloto real.


## 6. Glossário — preservado e ampliado
Triagem: classificação inicial e sugestão de encaminhamento. LLM: modelo de linguagem usado no teste. Revisão humana: conferência da equipe responsável antes do encaminhamento de um caso duvidoso ou decisão de um recurso. Prompt: instrução e contexto fornecidos ao modelo. JSON: formato textual estruturado para troca e validação de dados. Classificação: associação da entrada a uma categoria de saída. Caso fictício: cenário criado sem informações identificáveis. Resultado esperado: gabarito definido antes da execução. Resultado observado: resposta efetivamente devolvida pelo modelo. Critério de aceitação: condição objetiva usada na comparação. Escalonamento: encaminhamento de situação sensível, ambígua ou inválida a alguém responsável. Alucinação: informação plausível gerada sem fundamento na entrada ou fonte válida. Regra determinística: regra que produz a mesma saída para as mesmas condições. Viabilidade: adequação de uma hipótese a valor, risco, fontes, alternativas e recursos disponíveis.
