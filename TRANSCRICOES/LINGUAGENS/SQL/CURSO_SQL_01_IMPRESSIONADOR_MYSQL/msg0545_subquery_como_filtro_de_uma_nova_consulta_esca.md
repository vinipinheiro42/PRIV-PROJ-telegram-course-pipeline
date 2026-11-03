# Subquery como filtro de uma nova consulta (Escalar) - Exemplo 2

- **curso:** I — canal `2144844308`
- **msg_id:** `545`
- **capitulo no curso:** 45
- **modulos da grade que este video alimenta:** [8]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-06 12:18

> Texto original da mensagem: #F543 ext1

45. [MySQL] Subqueries
=3. Subquery como filtro de uma nova consulta (Escalar) - Exemplo 2

---

Nessa aula, a gente vai fazer mais um exemplo da situação em que a gente utiliza o BigQuery como o filtro de uma nova consulta. Nesse exemplo número 2, ele está perguntando quais produtos tem o preço unitario à cima da média. Bom, primeiro passo aqui, vai ser a gente selecionar a tabela de produtos, a gente pode visualizar os nossos produtos, contra um entre, e aí está lá. O que ele está perguntando para a gente é quais são os produtos da minha tabela de produtos, que tem o preço unitário acima da média, acima da média de preço de produtos. Bom, então uma primeira coisa que eu teria que descobrir, conseguia descobrir, é qual que é a média de preço unitário. Consegui fazer isso de que forma fazer um selecto de Edward, ou seja, da média, de preço unitário de produtos. Isso daqui vai me dar exatamente, exatamente, qualquer média de preços. Então selecionei ali, executei, e a média seria 1,7, 8,8, vírgula de 125, poderia fazer assim. Média igual a 1,7, 8,8, ponto 1,2,5. E aí, para conseguir visualizar apenas os produtos que estão acima da média, o que eu faria de dar uma entre aqui, de fazer aquela nossa organização de sempre. E aqui para filtrar, eu teria que colocar o E, preço unitário, é maior do que 1,7, 8,8, ponto 1,2,5. Bom, teve. Contra o Enter para executar, e eu teria todos esses produtos, ele é um total de 8 produtos. Se eu clicar aqui na coluna, eu consigo filtrar ali. Então, o produto mais barato que é, tem o valor a cima da média, seria a cadeira gamer, 1,800, depois 2,300, 2,800. E assim vai. Só que, essa média aqui, escrever essa média dessa forma, ou seja, primeiro descobrir qual que é média para depois colocar o valor aqui dentro, não é a maneira mais otimizada. Porque pode ser que eu tenha um novo produto cadastrado na minha tabela, ou o preço de algum produto aumenta ou diminui. Então, claro, essa média aqui, ela vai ser dinâmica, ela pode alterar a qualquer momento. E quando eu escrevo o valor aqui dentro dessa maneira, eu não vou conseguir visualizar essas mudanças, essas atualizações. Então, ideal mesmo seria, e em vez de fazer isso aqui, apagar e colocar todo esse selecto. Então, contra o C, A, aparentes, contra o V, e fecha ali. Vou dar um Enter aqui para a gente poder organizar. Eita lá. Então, conseguimos criar ali o nosso, a nossa subquery, colocando aquele cálculo de média, como uma subquery ali para fazer o filtro direto na minha consulta principal. Então, em vez de colocar o valor 1788.125, eu coloco a consulta que retorna esse resultado. Porque, se algum produto foi atualizado, se tiver a exclusão de um produto, a adição de um produto, esse cálculo aqui vai ficar 100% automático. Então, posso selecionar todos aqui, executar. Eita lá, vou ter exatamente o mesmo resultado, só que nessa opção aqui utilizando a subquery fica muito mais automático. Perfeito? Então, esse foi mais um exemplo ali de como utilizar subquery aqui no mais cá.
