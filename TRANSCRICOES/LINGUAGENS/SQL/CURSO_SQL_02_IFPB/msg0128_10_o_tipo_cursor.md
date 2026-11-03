# 10. O Tipo Cursor

- **curso:** IFPB — canal `1871064487`
- **msg_id:** `128`
- **capitulo no curso:** 9
- **modulos da grade que este video alimenta:** [10]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-07 04:57

> Texto original da mensagem: #F126 10. O Tipo Cursor

9. Integridade de Bancos de Dados
=Procedimentos Armazenados

---

Olá, pessoal! Nesse vídeo, eu vou falar para vocês sobre um tip especial de variável da linguagem PLPG SQL que é o tipo cursor. Vamos lá! Muitas vezes, nós temos que percorrer o resultado de consultas para realizar alguma tarefa no nosso procedimento amazenado. Para isso, nós temos que percorrer ter ativamente cada tupla recuperada no resultado de uma consulta. No último vídeo, nós vimos que o comando for, é uma solução prática que a gente prova de avisar para navegar nas tuvas no resultado de uma consulta. Entretanto, ele tem uma limitação. Nós vimos que a variável de controle precisa ser o tipo linha da tabela utilizada na consulta. Então, a gente teria que criar um registro que seria algo mais complicada. Entretanto, muitas vezes, a gente vai ter que percorrer o resultado de consultas que vão envolver mais de uma cabela, certo? Ou então, que podem ser executadas sobre divisões. Nesses casos, o furo já não se torva uma alternativa tão prática para realizar essa tarefa. Nesses casos, uma variável do tipo cursor pode ser uma solução bem mais prática que vai deixar essa tarefa bem mais simples para a gente na hora de escrever o nosso procedimento amazenado. E o que é um cursor? O cursor atua como se fosse um pateiro que navega nas tuvas no resultado de uma consulta, parecido com o conceito de pateiros que vocês estudaram lá na disciplina de linguagem de programação. O cursor sempre estará apontando para uma das tuvas recuperadas após a realização da consulta. Para já perder, ele pode ser movimentado para processar esse resultado. Aqui nesse slide, nós temos um exemplo ilustrano o que seria o um cursor, o funcionamento de um cursor. Vamos supor que aqui a gente realiza uma consulta, a gente seleciona todas as tuvas que já está pela empregada. E aqui nós temos o cursor que nesse momento está apontando para a primeira tuva do resultado da consulta que é a tuva do empregado João. Aqui nesse slide, o cursor já foi movimentado e ele agora está apontado para a tuva da empregada Maria. Da mesma forma que a gente movimentou para cá, pessoal, a gente pode utilizar esse cursor para navegar o resultado inteiro da consulta. A gente pode usar o cursor para navegar, para analisar cada tuva recuperada em uma consulta. E como a gente vai ver no próximo vídeo, a gente pode movimentar esse cursor de diversas formas. Ok? Bem pessoal, por enquanto é isso, espero que vocês estejam acompanhando e até o próximo vídeo. Até lá se cuidem e fiquem bem.
