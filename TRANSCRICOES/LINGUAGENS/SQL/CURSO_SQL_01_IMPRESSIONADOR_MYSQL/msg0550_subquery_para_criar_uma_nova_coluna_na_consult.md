# Subquery para criar uma nova coluna na consulta

- **curso:** I — canal `2144844308`
- **msg_id:** `550`
- **capitulo no curso:** 45
- **modulos da grade que este video alimenta:** [8]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-06 12:32

> Texto original da mensagem: #F548 ext1

45. [MySQL] Subqueries
=8. Subquery para criar uma nova coluna na consulta

---

Nessa aula, a gente vai ver uma nova aplicação ali da Subiquerry dessa vez, utilizando uma Subiquerry para criar uma coluna na nossa consulta. Essa seria a segunda possibilidade de utilizar Subiquerry. Então, nesse exercício aqui, ele está pedindo o seguinte, faça uma consulta que retorne todas as colunas da tabela de produtos, mais uma coluna com a média de preço unitária. Bom, retornar todas as colunas da tabela de produtos, a gente sabe fazer. Está na a, está no sangue, não é isso aqui? Então, vou fazer de safar, select esterístico, front, tabela, produtos, ponto e vírgula contra o entro. Então, isso aqui, a gente consegue fazer de olho fechado. Só que aqui está pedindo aqui, é a gente criar uma coluna extra aqui nessa nossa consulta. E essa coluna, ela vai ter ali a média de preço unitária. Então, qualquer média de preço, a média de preço é 2 mil, por exemplo. Então, eu quero uma coluna que me mostra aqui exatamente essa média de preço. Para a gente fazer isso daí, a gente vai fazer o seguinte, selecionar todas as colunas. Se eu quero mais uma, vou colocar uma vírgula aqui. E aqui eu vou ter que adicionar uma consulta, uma novo select. Certo? Vamos fazer do lado de fora antes da gente partir já para a solução final. Como é que eu descubro a média de preço unitário? Vou fazer um select, vou usar a função Everd, preço unitário, frontabela produtos, ponto e vírgula contra o entro. Descubri que a média de preço é 1.788. Como é que eu faço para pegar esse valorzinho e transformar uma coluna lá do meu select? Simples. Vou pegar isso aqui, contra o C, vírgula. Aqui eu vou abrir o parentes, contra o V, fecha parentes. Aí, eu posso aqui fazer aquele mesmo trabalho de identação. E aqui eu vou colocar essa média geral de preço. Preciso. Perfeito? Então, esse select aqui, eu coloquei aqui dentro, com o sendo uma coluna ali do nosso select mais externo. Vou selecionar aqui, vou executar e vai dar ela com resultado a média geral de preço. Olha que legal. Então, tenho todas as colunas ali da minha, do meu select da tabela de produtos, só que vai adicionar ali uma coluninha extra com a média geral de preço. Perfeito? Também se for num caso, é um exemplo aí da gente utilizar Subiquerry com uma nova coluna. É mais comum a gente utilizar Subiquerry na primeira aplicação que eu mostrei para vocês, como um filtro do nosso select principal, mas aqui seriam exemplos de como utilizar com criando uma nova coluna e na próxima aula a gente vai ver como utilizar a Subiquerry para utilizar como tabela ali no nosso select. Tá bom? Então isso, espero que tenha ficado claro, qualquer dúvida, só enviar aqui embaixo, um grande abraço, a gente se vê na próxima aula.
