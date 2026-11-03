# Definindo como padrão o nosso banco de dados

- **curso:** I — canal `2144844308`
- **msg_id:** `464`
- **capitulo no curso:** 33
- **modulos da grade que este video alimenta:** [1]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-09-07 16:00

> Texto original da mensagem: #F462 ext1

33. [MySQL] Instalação e Importação do Banco de Dados
=4. Definindo como padrão o nosso banco de dados

---

Essa vai ser uma dica rápida de uma configuração aqui que a gente vai conseguir fazer no MySQL, que vai ajudar muito aqui a gente na hora de criar os nossos códigos. Então, tem um detalhe aqui importante, que é o seguinte, a gente até agora tem 4 bancos de dados aqui no MySQL, temos o banco de dados base e os bancos Saquila, CIS e o World que são bancos de dados ali que já tinham no sistema, o base foi o que a gente cortou na aula passada. Como eu tenho vários bancos de dados aqui, quando eu for criar os meus códigos, o MySQL pode não saber exatamente qual é o banco de dados certo de onde ele vai buscar as informações que a gente quer. Então, por exemplo, se eu quiser buscar as informações de uma tabela de clientes, como é que ele vai saber que eu quero dar tabela de clientes que está aqui nesse banco de dados base? Como é que ele vai saber isso? Ele não vai saber exatamente. Existem formas da gente conseguir deixar claro para ele que eu quero visualizar dados de uma tabela, que estão em um banco de dados específico, mas tem uma maneira que bem simples a gente configurar um determinado banco de dados como sendo o padrão aqui para as nossas consultas. Então, por exemplo, eu não vou usar em nenhum momento esses três bancos de dados. Então, o que eu poderia fazer aqui no MySQL para facilitar minha vida? Eu poderia configurar o banco de dados base para ele ser o banco de dados padrão ali dos meus códigos. Então, sempre que eu quisesse selecionar dados de uma tabela, ele sempre vai saber que eu estou me referindo às tabelas desse banco de dados base. Então, para fazer essa configuração, vou clicar aqui com o botão direito e depois eu vou vir aqui set as default schema, vou clicar em set as default schema, ele vai deixar negrito esse banco de dados, significa que qualquer consulta que eu quiser fazer, ele sempre vai entender que eu quero fazer ao banco de dados base, né, as tabelas do banco de dados base. Então, uma configuração aí legal da gente fazer, clicar com o botão direito set as default schema. Depois eu vou mostrar para vocês formas da gente não precisar ficar fazendo isso, deixar isso aqui mais automático, mas no primeiro momento eu recomendo fortemente que você faça essa configuração para a gente ter, não tem nenhum tipo de problema, pelo menos no começo aqui das nossas aulas. Perfeito? Então, repetindo, botão direito em base, set as default schema e deixar aqui em negrito para garantir que ele vai ser o banco de dados padrão aqui dos nossos códigos. Perfeito? Então, é isso, uma dica rápida aí e a gente se vê na próxima.
