# Funções DAY, YEAR e MONTH

- **curso:** I — canal `2144844308`
- **msg_id:** `500`
- **capitulo no curso:** 39
- **modulos da grade que este video alimenta:** [4]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-05 22:43

> Texto original da mensagem: #F498 ext1

39. [MySQL] Funções de Texto e Data no MySQL
=9. Funções DAY, YEAR e MONTH

---

Fala pessoal, nessa aula, a gente vai começar a ver as funções de data numa SQL. Vamos começar com as funções day, month e year. São as funções ali que vão retornar o dia, o mês e o ano de uma determinada data. Vamos começar aqui, então, fazendo um exemplo utilizando a nossa tabela de clientes. Então, vou usar um select para selecionar essa tabela para a gente relembrar as informações que tem ali. Então, select todas as colunas na tabela cliente, contra o enter, e aí repara que uma dessas colunas é uma coluna de data de nascimento. Então, eu vou querer fazer a parte dessa coluna de data aplicar as minhas funções de day, month e year. Então, aqui embaixo, vou fazer o seguinte. Vou fazer um select. Eu vou retornar da minha consulta apenas as colunas de nome, data de nascimento para a gente poder fazer esse exemplo. Então, vamos lá. Select coluna de nome, vírgula, data de nascimento, from a tabela de clientes, contra o enter, e tá lá. Essas duas colunas aqui que a gente vai utilizar no nosso exemplo. Vamos começar, então, criando cada uma das funções. A primeira delas vai ser a função day para retirar o dia dessa data. Lembrando que aqui no mais que ele, a data, ela fica no formato americano. Então, começa com o ano, depois o mês, depois o dia. Então, se eu quiser retornar o dia dessas datas, ele vai me retornar o dia 7, dia 10, dia 3, 31, 1, 4, e assim vai. Então, vamos lá. Vou adicionar aqui uma nova coluna que eu vou chamar. Vou usar a função day, data de nascimento, s, dia, efeito, contra o enter para executar. E aí, tá lá. Dia 7, dia 10, dia 3, dia 31, dia 1, e por aí vai. Próximo passo agora vai ser usar a função manfo, função manfo, data de nascimento, s, mês. Vou usar o contra o enter mais uma vez, e agora eu tenho lá com o resultado os números dos meses. Então, tenho dia 7 aqui, do mês 8, mês 8, 10, 10, 2, 2, 3, 3, 8, 8. Então, tá lá. Os nossos resultados para fechar, vou usar aqui a função year, para retornar o ano da minha coluna de data. Então, year, data de nascimento, s, ano, perfeito? Então, tá lá. Todas essas funções aí, iniciais de data, day, month e year, vão ser lá de funções, vão ser funções muito importantes para a gente retirar essas informações ali da nossa coluna de data. A gente vai usar bastante, daí, ao longo do nosso curso, e aí, já viu aqui que a aplicação é bem simples. Então, isso se tiver qualquer dúvida, lembra que aqui, na área de dúvidas, tem um espaço para você mandar para nosso suporte e a gente poder te ajudar. Um grande abraço, a gente se vê na próxima aula.
