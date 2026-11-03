# DELETE - Deletando registros de uma tabela

- **curso:** I — canal `2144844308`
- **msg_id:** `530`
- **capitulo no curso:** 43
- **modulos da grade que este video alimenta:** [2]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-09-07 18:30

> Texto original da mensagem: #F528 ext1

43. [MySQL] CRUD
=8. DELETE - Deletando registros de uma tabela

---

Fala pessoal nessa aula, a gente vai aprender como deletar registros de uma tabela. Como assim? Imagina aí que eu tenho a minha tabela de matrícolas e algum aluno pediu o reenbolso. E eu preciso tirar esse aluno da minha tabela de matrícolas porque ele não faz mais parte ali da minha base de matrícolas. Então olha só, eu estou aqui com meu código para selecionar a tabela F matrícolas, vou executar. E tá lá, tenho lá os meus 6 matrícolas. Em cada um daqueles cursos ali. Então imagina o seguinte, imagina que na matrícolas número 6 que é referente ali a quem. Vamos relembrar quem são esses alunos. Então, from the alunos e select from the cursos. Fazer assim para a gente poder visualizar logo tudo. Então você selecionar ali e vou executar. Então, por exemplo, imagina aí que a matrícolas número 6 referente ao id de aluno igual a 4, ou seja, o Diego concurso de Power BI. Então imagina aí que o Diego que comprou o curso de Power BI e pediu o reenbolso. Então vou precisar tirar fora essa matrícolas 6 da minha tabela de F matrícolas. Então para fazer isso a gente vai utilizar o comando delet from. Então, eu basicamente vou especificar com a tabela que eu vou querer fazer aquela exclusão de um registro, no caso o registro que eu quero excluir vai ser essa linha daqui. Só que eu tenho que tomar muito cuidado porque eu tenho que especificar qual o linha que eu vou querer excluir. Então, no caso, eu vou utilizar o comando o air para filtrar e dizer que eu quero deletar especificamente ali a id de matrícolas igual a 6. Perfeito? Por isso que é muito importante a gente ter aqui na nossa tabela fato uma coluna também que seja uma chave primária que me permita fazer essas buscas, utilizar ali no filtro para fazer o delet, para fazer o update. Então vai ser exatamente essa coluna id de matrícolas. Que é uma chave primária, é por meio dela que eu vou conseguir ali acessar cada registro da minha tabela. No caso aqui o acesso que eu quero fazer é para excluir a linha 6. Então você selecionar esse meu código, vou executar. E agora você selecionar novamente aqui essas minhas tabelas e vou verificar que a matrícola lá de número 6, aqui na tabela de matrícoles, foi deletada. Perfeito? Então é assim que a gente faz para deletar registro de matabelas, utilizando ali o comando delet from e o comando o air para especificar qual linha, qual registro dessa tabela a gente vai querer excluir. Então é isso, um grande abraço, a gente se vê na próxima aula.
