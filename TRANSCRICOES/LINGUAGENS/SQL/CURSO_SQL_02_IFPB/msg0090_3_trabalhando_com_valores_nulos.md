# 3. Trabalhando Com Valores Nulos

- **curso:** IFPB — canal `1871064487`
- **msg_id:** `90`
- **capitulo no curso:** 8
- **modulos da grade que este video alimenta:** [2]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-09-08 14:58

> Texto original da mensagem: #F088 3. Trabalhando Com Valores Nulos

8. A linguagem SQL
=Manipulando Dados
==Consultas

---

Olá pessoal, nesse vídeo eu vou mostrar para vocês como a gente pode resolver consultas que envolvem a corporação com valores nulos. Imagina que eu quero resolver essa consulta porquê? Eu quero recuperar o nome dos empregados que não tem supervisor. Se a gente olhar aqui para a tabela supervisor, a tabela empregado, desculpe, é fácil a gente perceber que os empregados que não têm supervisões são os empregados que possuem o valor mulo para essa coluna supervisor aqui. Como é que a gente pode fazer para selecionar esses empregados? É bastante simples, a gente acrescenta aqui uma condição, o valor da coluna supervisor e no construção que a gente está dando aqui para a chbd. Com isso aqui, ele vai selecionar nessa tabela empregada, tem nos estupas, em que o valor da coluna supervisor é mulo. Nesse caso aqui vão selecionar as estupas dos empregados Carlos e Joaquim. Até em que ele não quer todas as informações, se ele quer apenas o nome. Então a gente vai projetar aqui apenas o nome do empregado. Vou realizar a minha consulta. Não tenho, eu tenho aqui Carlos e Joaquim justamente os únicos empregados que não têm supervisões. Pessoal, da mesma forma que a gente tem esse operador piso mulo, a gente pode usar também isso no último para fazer o contrário. Se eu especificar a minha consulta dessa forma, o que eu estou dizendo para essa chbd? Que eu quero todas as estupas da tabela empregado, que o jovalho da coluna supervisor é diferente de mulo. Nesse caso aqui eu vou pegar os empregados que tem supervisor. Se eu executar aqui essa consulta, a gente vai ter todos os empregados que têm supervisor. Dos os empregados, o valor da coluna supervisor é diferente de mulo. Faço meu pessoal, é cuidado que quando a gente vai fazer comparação com valores nulos, a gente não pode fazer isso aqui. Se a gente tentar usar o operador de hidrodade para verificar se é igual a mulo, o operador de diferença para verificar se é diferente de mulo, a pessoa não vai funcionar, o chbd vai retornar um resultado vazio, ok? Um bem pessoal, essa foi a preparação de valores nulos, espero que vocês tenham entendido e até o próximo vídeo, até lá se cuidem e fiquem bem.
