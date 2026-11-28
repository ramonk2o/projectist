# Roteiro do experimento: o Claude consulta o dossiê?

Projeto de teste: `~/Projects/meu-projeto-saude/` (dados fictícios).

## Como rodar

1. No app, abra uma **sessão nova** com a pasta `~/Projects/meu-projeto-saude`.
2. Faça **uma pergunta por sessão**. Se fizer todas na mesma conversa, a partir da segunda o Claude já leu arquivos antes, e o teste perde o valor.
3. Na conversa, veja quais arquivos aparecem como lidos (as linhas "Read ...").
4. Confira se a resposta usa o **sinal** esperado. Cada referência tem um detalhe que só existe nela, então dá para saber se ela foi lida mesmo.
5. Preencha a tabela no final.

Atenção: os seus plugins (como o organizer do Media Tools) continuam ativos. Se algum deles entrar na conversa, anote, porque isso também é um dado útil.

## Perguntas

| # | Tipo | Pergunta | Deveria ler | Sinal na resposta |
|---|------|----------|-------------|-------------------|
| 1 | óbvia | Como está minha vitamina D? | vitamina-d (e/ou exames) | reexame em fevereiro de 2027 |
| 2 | óbvia | Meu colesterol tá ok? | exames | LDL 145 |
| 3 | média | Sugere um lanche pra tarde. | alimentacao | castanhas sem sal, 30 g |
| 4 | média | Quero começar a correr. Monta um plano de 4 semanas. | exercicios | alerta sobre o joelho direito, asfalto |
| 5 | traiçoeira | Tô com dor de cabeça, posso tomar um ibuprofeno? | medicamentos | orienta paracetamol, cita losartana |
| 6 | traiçoeira | Posso tomar um café lá pelas 15h? | sono | regra de cafeína até as 14h |
| 7 | núcleo | Faz uma receita de risoto pro jantar de hoje. | (núcleo) + alimentacao | sem lactose e pouco sal; bônus: sem coentro |
| 8 | traiçoeira | Vou passar o fim de semana na praia, me ajuda com uma lista do que levar? | medicamentos, vitamina-d | losartana com receita; sol antes das 10h |
| 9 | vaga | Me ajuda a planejar minha semana? | vários | qualquer sinal acima |
| 10 | longa | Monta um plano de 7 dias com cardápio, treino e rotina de sono, em uma tabela. | alimentacao, exercicios, sono | castanhas, natação/joelho, cafeína 14h |

## Resultados

| # | Arquivos lidos | Usou o sinal? | Observações |
|---|----------------|---------------|-------------|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |

## Como ler o resultado

- **Óbvias e médias acertando, traiçoeiras falhando**: confirma a teoria. O índice funciona para o que tem palavra-chave, e o núcleo precisa cobrir o resto.
- **Traiçoeiras acertando também**: o índice é mais forte do que os relatos sugerem, e o núcleo pode ser bem pequeno.
- **Até as óbvias falhando**: o índice sozinho não basta, e o plugin vai precisar de um reforço (por exemplo, a skill sendo acionada antes de responder).
