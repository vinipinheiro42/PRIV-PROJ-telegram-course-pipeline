# Introdução

- **curso:** I — canal `2144844308`
- **msg_id:** `543`
- **capitulo no curso:** 45
- **modulos da grade que este video alimenta:** [8]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-06 12:11

> Texto original da mensagem: #F541 ext1

45. [MySQL] Subqueries
=1. Introdução

---

Fala galera, a partir dessa aula, a gente vai começar a falar sobre subqueries. Entendeu o que são subqueries e também fazer diversos exemplos para entender qual é a ideia por trás? Então, antes de mais nada, o que é uma subquerie? A gente pode resumir uma subquerie como sendo um select dentro de outro selecto, ou seja, uma query dentro de outra query. A gente até agora fez vários exemplos utilizando o selecto, mas a gente em nenhum momento experimentou colocar um selecto dentro de outro selecto. Existe essa possibilidade de dar para fazer isso e isso daí a gente chama de subqueries, né? Colocar um selecto dentro de outro selecto, cludo ali, isso daí vai permitir a gente conseguir fazer diversas análises ali e conseguir melhorar ainda mais as possibilidades aqui dentro. Bom, as subqueries podem ser utilizadas em três situações. A primeira delas seria utilizar a subquerie como filtro de uma nova consulta. Então, a gente tem lá um subquerie que pode ser usada para filtrar outras consultas. Seria basicamente pegar uma select e colocar dentro o lado filtro o air de uma selecto mais externo. Então, pensando ali no exemplo visual, eu tenho um select, colunas, frontabela, o air, uma coluna, vai ser igual a, e aí eu coloco um selecto aqui dentro. Então, vou ter uma consulta, um select mais externo, e aqui mais internamente, eu vou ter um outro selecto que seria minha subquerie, meu sub selecto. Bom, então a primeira possibilidade, a segunda possibilidade seria utilizar uma subquerie como uma nova coluna da nossa consulta. Bom, então, por exemplo, eu faço um select, seleciono colunas, vírgula, coloco o selecto aqui dentro, frontabela. Então, nessa possibilidade, eu comecei a criar uma nova coluna lá na minha consulta resultante que vai ser resultado aqui desse selecto. Então, vamos ver exemplo também, de como vai funcionar. E para fechar, podemos utilizar uma subquerie como fonte de dados de uma consulta principal, ou seja, utilizar uma subquerie como uma tabela na causa of from. Então, olha só, eu tenho um select, colunas, front, e aqui eu vou escrever, vou especificar ali um selecto que pode ser a tabela para um meu selecto mais exterior, nem mais externo. Tá bom? Lembrando que um selecto pode retornar como resultado uma tabela também. O detalhe importante aqui é que, se eu vou utilizar o selecto dessa maneira, eu preciso necessariamente dar um nome para essa tabela que eu vou utilizar aqui, utilizando alias. Tá bom? Essa é uma obrigatoriedade aqui, uma regrinha. Tá bom? Não posso esquecer desse detalhe. Então, basicamente, a gente pode utilizar subqueries nessas três situações. A ideia é que a partir das próximas aulas, a gente veja vários exemplos ali para entender como vai funcionar cada situação. Tá bom? Então, espero que tenha um grande abraço, nos vemos na próxima aula.
