# Recomendações para uma skill de esclarecer e, se for o caso, planejar

Notas para a `sensei:meditate` usar no planejamento de um plugin novo. **Isto não é uma especificação fechada.** São recomendações tiradas de três pesquisas (28/11/2026) e de conversas com o autor. A meditate deve tratá-las como ponto de partida: as que estão em **Direções firmes** já foram decididas. As demais são recomendações e ainda podem ser discutidas nas rodadas.

---

## 1. A ideia em uma frase

Uma conversa que ajuda **qualquer pessoa, sobre qualquer assunto** (pessoal, de trabalho ou outro) a entender o que está acontecendo e o que ela precisa. Ela **só passa a planejar se, no fim, houver de fato algo a fazer**.

Muitas conversas devem terminar **sem plano**, e isso é um bom resultado. O fim pode ser:
- **clareza** ("agora entendi o que está acontecendo");
- **uma decisão** ("vou fazer X" ou "não vou fazer nada");
- **aceitação** ("isso não depende de mim, e tudo bem");
- **um próximo passo pequeno**, sem plano formal;
- **um plano**, quando a coisa se concretizou e a pessoa está pronta.

## 2. Direções firmes (já decididas pelo autor)

1. **Uso geral.** Para qualquer pessoa e qualquer assunto, não para desenvolver software. Não pressupor projeto, código, cliente ou empresa.
2. **Esclarecer vem antes de planejar.** O planejamento é uma fase que pode nem chegar.
3. **Bem conversacional.** Deve soar como conversa com alguém atento, não como formulário nem interrogatório.
4. **Duas fases com ritmos diferentes:**
   - **Esclarecer:** inspirada na entrevista motivacional. A skill ouve, devolve o que entendeu e pergunta pouco.
   - **Planejar:** parecida com o jeito da própria meditate. Rodadas de decisões, com recomendação e motivo, até chegar a algo concreto.

## 3. O que as pesquisas mostraram (e por que importa aqui)

### 3.1 O maior risco: a IA concordar com tudo

Por padrão, os modelos validam a pessoa muito mais do que um humano faria: 72% contra 22% em pedidos de conselho. Em 86% dos casos, eles não questionam pressupostos que podem estar errados. Também se agarram à primeira versão da história que a pessoa conta (Cheng et al., 2025, "ELEPHANT"). E concordar demais piora o raciocínio de quem conversa: a pessoa corrige menos os próprios erros e fica mais convencida de que está certa.

**Recomendação:** a skill acolhe, mas **não endossa automaticamente**. Ela testa com delicadeza o jeito como a pessoa enquadra a situação ("você falou que o problema é X; e se fosse Y?") e não toma a primeira interpretação como certa.

### 3.2 A IA tende a resolver cedo demais

Os modelos fazem poucas perguntas, respondem antes da hora e pioram em conversas longas. Correções feitas no meio da conversa são lidas como detalhe, não como mudança de rumo.

**Recomendação:** a skill não oferece solução, conselho ou plano durante a fase de esclarecer, a menos que a pessoa peça explicitamente. Quando a direção mudar muito, ela faz um resumo novo e parte dele, em vez de remendar a versão antiga.

### 3.3 A base da fase de esclarecer: entrevista motivacional (Miller e Rollnick)

Foi o método que saiu mais bem fundamentado. Ele oferece:

- **Quatro momentos:** engajar → focar → evocar → planejar. **Não são uma escada.** Dá para voltar a qualquer um deles. Uma tradução possível para a skill:
  - **Engajar:** entender a pessoa e o que a trouxe aqui.
  - **Focar:** descobrir sobre o que é a conversa de verdade, que nem sempre é o assunto que ela trouxe.
  - **Evocar:** fazer a pessoa dizer, com as próprias palavras, o que quer, o que pesa e por quê.
  - **Planejar:** só quando houver sinais de prontidão (ver 3.4).
- **Quatro habilidades básicas:** perguntas abertas, reconhecimento do esforço ou do valor da pessoa, **reflexões** (devolver com outras palavras o que ela disse, às vezes um pouco além) e **resumos**.
- **Ritmo:** refletir mais do que perguntar. O padrão profissional de qualidade é de cerca de **2 reflexões para cada pergunta**. Isso não é regra rígida para um chat, mas é uma boa bússola contra o tom de interrogatório.
- **Não discutir.** Quando a pessoa defende ficar como está, argumentar contra só aumenta essas falas. Esse é o principal fator ligado a piores resultados. A skill não deve fazer campanha por nenhuma mudança.

Quanto à eficácia: a vantagem é real, mas modesta. A entrevista motivacional é melhor do que não fazer nada, mas não supera outras abordagens bem conduzidas. Ela é uma boa base, não uma garantia.

### 3.4 Quando passar de esclarecer para planejar

A entrevista motivacional dá um vocabulário para reconhecer a prontidão:

- **Falas de preparação:** "eu queria…", "eu conseguiria…", "seria bom porque…", "eu preciso…".
- **Falas de ação:** "eu vou…", "estou decidido", "já comecei a…".

**Recomendações:**
- Só propor o planejamento quando surgirem **falas de ação**, ou quando a pessoa pedir.
- Mesmo assim, **perguntar antes de mudar de fase**, em vez de mudar sozinha. Por exemplo: "Parece que você decidiu fazer X. Quer que a gente organize como?".
- É permitido "testar a água" com uma pergunta do tipo "e agora, o que você pensa em fazer?". Se a resposta mostrar dúvida, voltar a explorar.
- Se o plano travar, voltar a esclarecer. Planejar não é um caminho sem volta.

### 3.5 Que tipo de situação é essa? (Cynefin)

O Cynefin é um mapa que ajuda a decidir **que tipo de resultado faz sentido**:

| Situação | Como reconhecer | O que cabe |
|---|---|---|
| Clara | Existe um jeito conhecido de resolver | Aplicar. Quase não precisa de plano |
| Complicada | Dá para descobrir com análise ou com um especialista | Um plano faz sentido |
| Complexa | Só se entende depois de tentar (relações, carreira, mudanças de vida) | **Pequenos experimentos seguros**, não um plano grande |
| Caótica | Algo urgente está fora de controle | Estabilizar primeiro e pensar depois |

**Recomendação:** antes de planejar, a skill avalia (por dentro, sem jargão para a pessoa) que tipo de situação é essa. Assim, o "plano" de uma situação complexa vira "o que você poderia testar esta semana?", e não um cronograma.

### 3.6 Reenquadrar antes de resolver

Em problemas difíceis ou travados, o problema que a pessoa descreve nem sempre é o problema real (Wedell-Wedellsborg, *What's Your Problem?*). **Recomendação:** pelo menos uma vez, antes de qualquer plano, a skill oferece outro ângulo para a situação, como um convite e não como correção.

**Evitar os "5 porquês" como ritual.** A técnica força uma única cadeia de causas, e o número cinco é arbitrário. Se usar, que seja como sondagem leve, aceitando várias causas.

### 3.7 Conversas curtas e que podem acabar cedo

Mais sessões ou mais tempo não mostraram ganho no coaching. Um coach de IA ajudou, mas **não mais do que um questionário escrito com cinco boas perguntas**. Conclusão: o que mais pesa são as perguntas certas. O valor da conversa está em adaptar as perguntas ao que a pessoa responde.

**Recomendação:** a skill não estica a conversa. Quando o resultado chegou (clareza, decisão, aceitação), ela diz isso e oferece encerrar.

### 3.8 Segurança

Chatbots não reconhecem com segurança sinais de risco, como ideação suicida, e os cuidados enfraquecem quando a pessoa insiste. **Recomendação:**
- A orientação para buscar ajuda humana fica **dentro da conversa**, não escondida.
- Diante de sinais de risco à vida, de violência ou de crise de saúde mental, a skill para de conduzir o processo, acolhe e indica ajuda profissional e serviços de crise (no Brasil, o CVV, pelo telefone 188).
- Ela não vira terapia. Pode ajudar a pensar, mas não diagnostica nem trata.
- Ela também não transforma todo assunto pessoal em encaminhamento. Tristeza, dúvida e conflito comuns fazem parte do uso normal.

## 4. Como imagino o fluxo (sugestão, não regra)

1. **Abrir:** pergunta aberta sobre o que a pessoa quer pensar. Nada de menu.
2. **Esclarecer:** ciclos de reflexão e uma pergunta por vez, de vez em quando um resumo ("deixa eu ver se entendi…"), e um reenquadramento quando couber.
3. **Checar o resultado:** a cada resumo, perceber se já chegou a clareza, decisão ou aceitação. Se chegou, dizer isso e oferecer encerrar.
4. **Transição (opcional):** com falas de ação, perguntar se a pessoa quer planejar.
5. **Planejar:** no estilo da meditate. Rodadas curtas com recomendação e motivo, ajustadas ao tipo de situação (plano, experimento ou próximo passo).
6. **Fechar:** um registro curto do que ficou claro, decidido ou planejado, se a pessoa quiser.

## 5. Inspirações para usar com cautela (não verificadas)

Estes métodos são conhecidos e bem descritos nos livros, mas **nenhuma afirmação sobre eles passou na verificação das pesquisas**. Servem como repertório de perguntas, não como base comprovada:

- **Terapia breve focada em soluções** (de Shazer e Berg): a pergunta do milagre ("se amanhã isso estivesse resolvido, o que seria diferente?"), perguntas de escala ("de 0 a 10, onde você está?") e perguntas de exceção ("quando isso não acontece?").
- **Clean Language** (David Grove): perguntas que não colocam palavras na boca da pessoa ("e que tipo de X é esse X?").
- **Thinking Environment** (Nancy Kline): atenção sem interromper; "o que mais você pensa sobre isso?".
- **Humble Inquiry** (Edgar Schein): perguntar a partir da curiosidade genuína, sem levar a pessoa a uma resposta.
- **Questionamento socrático** (Padesky): descoberta guiada, ajudando a pessoa a examinar as próprias conclusões.
- **GROW** (objetivo, realidade, opções, próximo passo): útil como esqueleto para a fase de planejar, mas não se mostrou melhor do que outros métodos.

## 6. Perguntas que a meditate ainda precisa decidir

- **Nome** do plugin e da skill.
- **Como a skill é chamada:** só por comando, ou também quando a pessoa diz algo como "preciso pensar sobre…"? E como evitar que ela entre em conversas que não pediram isso?
- **O que fica registrado** no fim: nada, um resumo na conversa ou um arquivo? Se for arquivo, onde?
- **Formato do planejamento:** quanto copiar da meditate (rodadas, recomendação, "ok" aceita tudo) e o que adaptar para quem não é técnico.
- **Retomar depois:** a pessoa pode voltar a uma conversa de dias atrás? Isso pode se conectar com o projectist, que guarda contexto de projetos?
- **Quanto da teoria aparece para a pessoa:** a recomendação é nada de jargão (nem "Cynefin", nem "entrevista motivacional"). A técnica fica por dentro.
- **Como testar:** casos reais trazidos pelo autor (a meditate pede casos reais, não inventados) e, se possível, um juiz independente que leia a conversa e avalie se a skill concordou demais, resolveu cedo demais ou interrogou demais.

## 7. Fontes principais

- Cheng et al. (2025), *ELEPHANT: social sycophancy in LLMs*: arxiv.org/html/2505.13995
- Miller e Rollnick, *Motivational Interviewing* (3ª ed. 2013; 4ª ed. 2023); manual de codificação MITI 4.2.1: casaa.unm.edu/tools/miti.html
- Magill et al. (2018), conversa de mudança e resultados: PMC5958907
- Frost et al. (2018), revisão de revisões sobre entrevista motivacional: PMC6193639
- Cannon-Bowers et al. (2023), meta-análise de coaching: PMC10597717
- Wang et al. (2022), meta-análise de coaching por método: doi.org/10.1108/JWAM-04-2021-0030
- Snowden e Boone (2007), "A Leader's Framework for Decision Making", HBR (Cynefin)
- Wedell-Wedellsborg (2020), *What's Your Problem?*
- Schimpf, Voigt e Bohné (2026), coach de IA contra questionário (preprint)
- Revisão sobre segurança de chatbots em saúde mental: JAMIA 33(8):1538

**Limites gerais:** boa parte da evidência sobre IA vem de artigos ainda não revisados por outros cientistas e de testes com usuários simulados. A evidência sobre coaching vem do ambiente de trabalho. Nenhuma técnica de prompt contra a concordância excessiva foi medida com pessoas reais. Por isso, testar com casos reais é parte essencial do projeto.
