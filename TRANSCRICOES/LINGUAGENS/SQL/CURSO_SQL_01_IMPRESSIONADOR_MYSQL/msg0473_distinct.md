# DISTINCT

- **curso:** I — canal `2144844308`
- **msg_id:** `473`
- **capitulo no curso:** 34
- **modulos da grade que este video alimenta:** [1]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-09-07 16:33

> Texto original da mensagem: #F471 ext1

34. [MySQL] Consultas Básicas
=9. DISTINCT

---

Nessa aula, a gente vai aprender a utilizar o comando distinte, que vai permitir selecionar os valores distintos de uma determinada coluna da nossa tabela. Então, vamos lá. Para esse exemplo, a gente vai tentar descobrir quais são as marcas de produtos que a gente tem lá na tabela de produtos. Para isso, eu comecei aqui deixando um selecte asterisco, tabela de produtos para a gente selecionar toda essa tabela e relembrar as informações que a gente tem ali. Então, vou dar um control enter aqui nesse código, você pode copiar ele aí e executar também. E aí, então, lá, a gente tem essa tabela aqui, e dentre essas colunas, a gente tem aqui uma coluna chamada marca produto. Se a gente olhar para essa coluna, alguma dessas marcas se repetem. Eu tenho a Dell, a Samsung, depois a Dell aparece de novo, tem depois a marca Samsung e de novo, e por aí vai. Como é que eu faço para descobrir? Então, qual é a lista de marcas distintas, sem nenhuma repetição? Bom, fazendo por etapas, eu poderia tentar o seguinte. Eu poderia começar tentando fazer um selecte selecionando a coluna marca produto da tabela de produtos. E vamos dar um olhado no resultado que a gente vai ter a partir disso daí. Então, a executer e aí, então, lá, selecte marca produto, from produtos, vai me retornar essa listinha aqui de valores. Então, se você reparar, ele vai me retornar exatamente a coluna de marca e vai repetir ali os valores da mesma forma como a gente tem na nossa tabela. Então, Dell aparece aqui, depois Samsung e Logtech, depois Dell e Dell de novo, depois Samsung reparece e assim vai. Então, ainda não é isso que eu quero. Eu não quero selecionar a coluna de marca. Eu quero selecionar apenas os produtos, eu quero apenas as marcas distintas da minha tabela de produtos. Então, para fazer isso, daí, eu vou usar o comando distinte. Então, a única coisa que eu vou ter que mudar aqui seria, logo depois do selecte, e antes, dessa coluna, eu inserir o distinte, o comando distinte. Coloquei em minúsculo, poderia ter deixado, mas eu gosto de deixar sempre em maiúsculo. Então, olha só, como é que eu vou fazer a leitura disso aqui? Selecte, ou seja, selecione os valores distintos da coluna de marca e da tabela de produtos. Então, se eu executar isso daqui, repare que agora eu vou ter uma lista menor de valores, e esses valores aqui, eles não se repetem. Eu tenho cada uma dessas marcas aparecendo uma única vez. Então, a forma de selecionar os valores distintos de uma tabela seria, exatamente, utilizando ali o distinte, logo antes da coluna que eu quero descobrir os valores distintos. Perfeito? Então, dica aí uma lista legal para você descobrir os valores distintos de uma coluna, é usando o comando distinte. A gente se vê na próxima aula.
