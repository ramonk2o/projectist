# Especificação: plugin `projectist`

Plano do plugin para construção com o sensei. Reúne tudo o que foi decidido em conversa de planejamento (27–28/11/2026), incluindo os testes que embasam a arquitetura.

## 1. Propósito

Manter o contexto de **qualquer tipo de projeto** (saúde, aulas, pesquisas, trabalho criativo) em arquivos curtos que o Claude consulta **só quando precisa**, para que as conversas dentro do projeto fiquem mais ricas sem inchar o contexto.

O material entra por três caminhos: arquivos que o usuário solta numa pasta, coisas ditas na conversa ("salva isso") e pesquisas na internet. Tudo é digerido em referências por assunto, indexadas no CLAUDE.md.

**Inspirações:**
- A skill `organizer` do plugin mediatools: pasta de entrada, referências indexadas, pendências como issues.
- O padrão "LLM Wiki" de Karpathy (abr/2026): fontes brutas imutáveis, wiki compilado pelo agente, arquivo de esquema (CLAUDE.md), e as operações ingest / query / lint.

**Diferença para a memória automática do Claude:** a memória é pessoal e fica fora do projeto. O projectist guarda o contexto dentro do projeto, versionável e compartilhável.

## 2. Nomes

- **Plugin:** `projectist`
- **Skill:** `wiki` (comando: `projectist:wiki`)
- Uma skill só, com várias ações. Todas mexem nos mesmos arquivos, e uma skill a mais seria outra descrição disputando o acionamento.

## 3. Estrutura de pastas no projeto

```
meu-projeto/
├── CLAUDE.md                     ← bloco do wiki: núcleo + índice + instrução de sugerir
├── _in/                          ← arquivos soltos e pesquisas esperando digestão
├── _src/                         ← originais já digeridos, com data no nome; nunca editados
├── _ref/                         ← referências, uma por assunto
├── _issues/                      ← pendências, uma por arquivo (só existe sem GitHub)
├── _log.md                       ← diário do que entrou no wiki e quando
├── 2026-11-28_aula-nutricao.md   ← saídas de trabalho do usuário
└── 2026-11-30_apresentacao.pptx
```

Regras:
- As pastas de serviço levam `_` na frente: ficam no topo da listagem, separadas do conteúdo.
- `_issues/` só é criada quando o projeto não está no GitHub e surge a primeira pendência.
- A raiz do projeto é para **saídas de trabalho** (textos, aulas, apresentações), nomeadas `YYYY-mm-dd_nome`. Elas **não entram no índice**. Se uma saída tiver algo que valha guardar, o caminho é "salva isso" ou a digestão.
- `_ref/` fica plana na primeira versão. O teste passou com 30 arquivos soltos (seção 9). Subpastas por área podem virar uma proposta da checagem no futuro.

## 4. O bloco no CLAUDE.md

A skill escreve **só dentro de um bloco delimitado** por marcadores de início e fim, e nunca toca no que o usuário escreveu fora dele. O formato exato dos marcadores fica para o sensei definir.

Conteúdo do bloco, nesta ordem:

1. **Abertura:** uma ou duas frases sobre o que é o projeto (vem da pergunta feita na criação).
2. **Núcleo (sempre vale):** poucas linhas com o que o Claude nunca pode ignorar. Uma linha por item.
3. **Índice:** tabela de gatilhos, descrevendo *quando* consultar cada referência, não um resumo dela:

   ```markdown
   | Quando a conversa envolver...       | Leia                                  |
   |-------------------------------------|---------------------------------------|
   | comida, receitas, lanches, dieta    | [alimentacao.md](_ref/alimentacao.md) |
   ```

4. **Instrução fixa de sugerir:** o Claude deve oferecer salvar quando surgir uma decisão, um fato ou uma preferência importante na conversa, e oferecer anotar uma pendência quando faltar algo. Essa instrução mora no CLAUDE.md porque a skill não está ativa durante as conversas comuns.

Exemplo de bloco preenchido:

```markdown
## Núcleo (sempre vale)
- Intolerância à lactose. Nunca sugerir laticínios sem alternativa sem lactose.
- Hipertensão leve. Evitar sugestões com muito sódio.
- Decisão de 22/11/2026: não começar suplemento sem falar com a médica.
```

### Núcleo: regras

- A **skill propõe e o usuário aprova**. Nada entra no núcleo sem aprovação.
- Critério para propor: **algo que, se esquecido, causa um erro grave** (restrições, alergias, decisões que não podem ser contrariadas).
- Cada item tem no máximo uma linha. O núcleo deve continuar curto.
- O núcleo existe para cobrir o caso em que o Claude não sabe que precisa de um contexto. Por exemplo, ele não abre o arquivo de alimentação quando a pergunta não parece ser sobre comida.

## 5. Formatos dos arquivos

### Referência (`_ref/<assunto>.md`)

```markdown
---
updated: 2026-11-27
sources: [_src/2026-11-20_exame-sangue.pdf, _src/2026-11-27_research-vitamina-d.md]
---
# Vitamina D

- Último valor: 22 ng/mL (20/11/2026), abaixo do ideal.
- ...

See also: [Exames](exames.md)
```

- **Uma referência por assunto, não por arquivo de origem.** Três documentos sobre o mesmo tema viram uma referência só.
- Curta e focada. O Claude escolhe bem *qual arquivo* abrir, mas não é bom em ler só um trecho de um arquivo grande.
- Toda afirmação é rastreável até uma fonte em `_src/`.
- Os campos `updated` e `sources` e a linha "See also" ficam sempre em inglês, em qualquer idioma do wiki, para que os nomes não mudem para quem os lê (antes eram `atualizado`, `fontes` e "Ver também"). Título e conteúdo seguem o idioma do wiki.
- **"See also"** com links Markdown normais (`[Nome](arquivo.md)`), não `[[wikilinks]]`. Os testes mostraram o Claude seguindo esses links para abrir arquivos vizinhos úteis.

### Fonte (`_src/YYYY-mm-dd_nome.ext`)

- Original digerido, movido de `_in/`, com a data no nome. **Nunca é editado.**
- Uma nota registrada da conversa ou uma pesquisa também vira fonte, em Markdown, com o tipo (`conversation`, `research`), a data e, numa pesquisa, a pergunta e os links. O prefixo do nome (`conversation-`, `research-`), as chaves e os valores ficam sempre em inglês, como os campos das referências (antes eram `conversa`, `pesquisa`, `tipo`, `data` e `pergunta`).

### Diário (`_log.md`)

Uma linha por evento: data, o que entrou ou mudou, e para quais referências foi.

```markdown
- 2026-11-20: exame de sangue digerido em [Exames](_ref/exames.md) e [Vitamina D](_ref/vitamina-d.md).
- 2026-11-22: decisão incluída no núcleo: nada de suplemento sem falar com a médica.
```

### Pendência local (`_issues/<n>-<slug>.md`)

Espelha uma issue do GitHub, com uma pendência por arquivo:

```markdown
---
title: Adicionar os exames
status: open
created: 2026-11-28
---
O usuário pediu para adicionar os exames depois. ...
```

- Numeração sequencial, sem reaproveitar números.
- Quando é resolvida, ela **continua lá**, com `status: closed` e `closed: <data>`, como uma issue fechada.
- Chaves e valores sempre em inglês, em qualquer idioma do wiki (antes eram `status: aberta`/`fechada` e `criada`).

## 6. Ações da skill

| Ação | Pedido real do usuário | O que acontece |
|---|---|---|
| Criar o wiki | (pedido explícito, ou automático no primeiro pedido de qualquer outra ação) | Cria a estrutura e o bloco no CLAUDE.md; pergunta em uma frase do que é o projeto e escreve a abertura, com núcleo e índice vazios; avisa o que criou. |
| Salvar | "salva isso" | Digere direto em `_ref/` (cria ou atualiza a referência), registra uma nota em `_src/`, atualiza o índice e o `_log.md`, e mostra o que salvou e onde. |
| Pesquisar | "pesquisa a melhor forma de estruturar uma aula desse tipo" | Pesquisa num **subagente** separado e salva o resultado (resumo, links e data) em `_in/`. **Não digere**: só sugere digerir, e digere se o usuário confirmar. |
| Digerir | "digere os arquivos" | Processa tudo em `_in/`, cria ou atualiza referências, atualiza índice e `_log.md`, move os originais para `_src/` com data, roda a checagem leve e procura lacunas. |
| Pendência | "Anota aí que eu preciso adicionar os exames depois." | Cria uma issue no GitHub se o projeto estiver lá; senão, um arquivo em `_issues/`. |

### Detalhes por ação

**Salvar**
- Salva sem pedir confirmação antes, e mostra o resultado.
- **Pergunta só quando** o "isso" for ambíguo ou quando contradisser algo já salvo (seção 7).
- O conteúdo é digerido, ou seja, reescrito como texto da referência. A frase do usuário só é guardada ao pé da letra quando as palavras exatas importam.

**Pesquisar**
- Num projeto com wiki, toda pesquisa feita por essa ação fica salva em `_in/`.
- O subagente mantém a conversa principal limpa: só o resumo volta.
- Guardar um resumo próprio com os links, nunca copiar páginas.
- Data sempre registrada, porque informação de pesquisa envelhece.

**Digerir**
- A entrada fica vazia no final. Isso indica que está tudo processado.
- Se o material novo contradiz uma referência, segue a regra de conflitos.
- Durante a digestão, se o material citar algo que não está no wiki (por exemplo, um laudo de outubro mencionado num exame), a skill **oferece anotar como pendência**.
- Se a digestão trouxer algo que se encaixa no critério do núcleo, a skill **propõe** incluí-lo.
- Quando o item que uma pendência esperava chega e é digerido, a skill **fecha a pendência sozinha e avisa**.

**Pendência**
- Pode nascer de um pedido do usuário ou de uma oferta da skill (na digestão ou na checagem).
- Se um projeto local passar a ter GitHub, a skill **oferece uma vez** transformar as pendências abertas de `_issues/` em issues, na primeira ação depois de detectar o GitHub.

## 7. Regras gerais

- **Conflitos nunca são sobrescritos em silêncio.** Se uma informação nova contradiz uma antiga, a skill mostra as duas e pergunta.
- **Fontes são imutáveis.** `_src/` só recebe arquivos, nunca é editada.
- **A skill só escreve dentro do bloco dela no CLAUDE.md.**
- **Separar tipos de informação** dentro das referências quando fizer diferença: fatos, decisões (com o porquê) e preferências envelhecem de jeitos diferentes.
- **Sugestões durante conversas comuns** (salvar, anotar pendência, digerir depois de uma pesquisa) vêm da instrução fixa do CLAUDE.md. O Claude sugere e não age sem um sim.

## 8. Checagem

| Quando | Escopo |
|---|---|
| Depois de cada digestão | leve: só os arquivos que mudaram |
| Quando o usuário pede ("checa o wiki") | completa |

**Quem faz:**
- **Script** para o que é mecânico, porque não erra nem gasta tokens: referência fora do índice, entrada do índice apontando para arquivo inexistente, link quebrado, referência grande demais, núcleo longo demais, arquivos esquecidos em `_in/`.
- **Agente** para o que pede julgamento: referências que se contradizem, sobras (conteúdo duplicado ou desatualizado), assuntos que deveriam ser juntados ou divididos, lacunas que viram pendência. O agente lê o wiki sem a conversa, por isso enxerga contradições que quem escreveu deixaria passar.

**Resultado:** a checagem **aponta e propõe a correção**, e o usuário aprova antes de qualquer mudança.

## 9. Evidências dos testes

Testes rodados em 27–28/11/2026 com `claude -p`, uma sessão nova por pergunta, com acesso só de leitura:

| Cenário | Resultado |
|---|---|
| 6 referências, 10 perguntas (óbvias, traiçoeiras e vagas), 2× cada | 20/20: abriu o arquivo certo e usou o detalhe que só existia nele |
| 30 referências, com e sem a frase "consulte antes de responder", 7 perguntas, 2× cada | 28/28; a frase não fez diferença |
| Conversa longa (2 tarefas pesadas, uma armadilha, compactação forçada, 2 perguntas depois), 4 conversas | 12/12, inclusive depois da compactação |

Conclusões para o desenho:
- Um índice de gatilhos no CLAUDE.md, mais o núcleo, basta para o caso básico. **Hook de compactação não é necessário por ora.**
- O CLAUDE.md **não é carregado** quando o projeto está dentro da pasta temporária do sistema (`/private/tmp`). Vale saber ao testar o plugin.
- Limite: as perguntas eram de saúde, bem delimitadas. Projetos com assuntos mais misturados (aulas, pesquisas longas) ainda não foram testados.

Projetos de teste disponíveis: `~/Projects/meu-projeto-saude` (6 referências) e `~/Projects/meu-projeto-saude-estresse` (duas variantes com 30 referências). Eles usam a estrutura antiga (`dossie/`) e precisam ser adaptados para a nova.

## 10. Fora da primeira versão (ideias para depois)

- **Hook de compactação**, que recoloca núcleo e índice depois da compactação. Só se o uso real mostrar falhas.
- **Lembrete a cada mensagem via hook.** Mesma condição.
- **Subagente "bibliotecário"**, que lê muitas referências e devolve só o que importa. Para wikis muito grandes.
- **Subpastas em `_ref/` e índice em dois níveis**, quando o wiki crescer.

## 11. Pontos em aberto para o sensei

- Verificar se já existe um plugin chamado `projectist` no marketplace de destino.
- O formato exato dos marcadores do bloco no CLAUDE.md.
- O tamanho máximo de uma referência e do núcleo (os limites que o script da checagem vai usar).
- O idioma das referências e do bloco: o do usuário, ou o do projeto?
- A relação com o `organizer` do mediatools: o projectist pode virar o motor genérico do qual o organizer seria a versão para projetos de cliente. Isso não foi decidido.
- A invocação: o modelo pode acionar a skill sozinho, mas criar issues no GitHub é uma ação com efeito externo. Definir se ela pede confirmação.
