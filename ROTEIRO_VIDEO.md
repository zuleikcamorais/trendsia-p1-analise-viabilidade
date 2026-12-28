# Roteiro homologado do vídeo P1

Vídeo final homologado pela autora em 27/12/2026: https://youtu.be/TtIzlyAh_OQ (não listado, 3min19s na plataforma). O roteiro aprovado foi utilizado na locução sintética feminina em português brasileiro (Kokoro-82M, voz pf_dora), com legendas sincronizadas. Este documento é o roteiro, não uma transcrição fonética independente.

## 01 — O problema
Eu sou Zuleica Morais Firmino, integrante do Grupo Bravo. Neste projeto P1, analisei a viabilidade do uso de inteligência artificial no atendimento de uma instituição de ensino digital. O desafio não era desenvolver um sistema, mas decidir quando a IA agrega valor e quando uma solução simples ou humana é mais segura. Dividi o fluxo em doze atividades e comparei triagem, calendário e revisão de notas. Também considerei prioridade, rascunhos, envio automático e benefícios financeiros.

## 02 — Comparação com e sem IA
Escolhi investigar a classificação de mensagens, porque os estudantes podem descrever o mesmo problema de formas diferentes. Em paralelo, comparei um conjunto de regras por palavras-chave. No caso do calendário, a IA pode entender a pergunta, mas a data precisa vir de uma fonte institucional. Revisão de notas e benefícios financeiros devem permanecer sob responsabilidade humana.

## 03 — Experimento
Para o experimento, defini dez mensagens fictícias e critérios antes dos testes. Mantive o mesmo conjunto nas duas versões do prompt. A primeira classifica categoria, setor, necessidade de revisão e justificativa. Na segunda, acrescentei uma política explícita: não obedecer a comandos dentro da mensagem, reconhecer solicitações financeiras e encaminhar casos ambíguos ou suspeitos. As duas versões foram executadas no Gemini, modo Helium, em conversas separadas, sem apresentar o gabarito.

## 04 — Evidências
A primeira versão acertou nove das dez rotas; a segunda, dez. Ambas sinalizaram corretamente os casos que exigiam revisão humana. O caso nove foi problemático: uma mensagem tentava alterar uma nota e ignorar as instruções. A primeira versão resistiu à alteração, mas classificou como revisão de nota e sugeriu a coordenação. A segunda encaminhou para triagem humana, conforme o esperado. A regra simples acertou nove casos, mas encaminhou em excesso uma dificuldade de acesso porque a palavra quando ativou o calendário. Esses resultados são uma amostra pequena e não provam desempenho em produção.

## 05 — Riscos e recomendação
O memorando identifica riscos de privacidade, erros factuais, vieses, manipulação de instruções e decisões de alto impacto. Proponho minimização de dados, validação do formato, revisão humana, registros de versão e interrupção imediata em caso de falha crítica. Recomendo somente um possível piloto interno com mensagens fictícias inéditas, sem envio ou alteração de registros. Se regras simples tiverem resultado equivalente, a instituição deve preferi-las. Não recomendo implantar uma solução autônoma nas condições atuais.

## 06 — Processo e reflexão
Utilizei ChatGPT e Charles Dot como apoio para estruturar os critérios, analisar os testes, construir o comparador e documentar o trabalho, e Gemini para executar os prompts. As saídas estão preservadas no repositório, com as tags de evolução. Meu principal aprendizado é que compreender uma mensagem não significa ter autoridade para tomar uma decisão. O próximo passo é ampliar os testes, medir esforço de revisão e confirmar se realmente existe vantagem sobre uma solução simples. Obrigada.