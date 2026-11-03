# 7. Entidades Fracas

- **curso:** IFPB — canal `1871064487`
- **msg_id:** `16`
- **capitulo no curso:** 2
- **modulos da grade que este video alimenta:** [12]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-06 14:51

> Texto original da mensagem: #F014 7. Entidades Fracas

2. O modelo entidade-relacionamento
=O modelo entidade-relacionamento
==Vídeos

---

O pessoal, nesse vídeo, eu vou falar com vocês sobre o conceito de entidades fracas. Entidades fracas são entidades com a existência, depende de uma outra entidade. O que isso significa? Significa que uma instância de uma entidade fraca, ela só pode existir se ela tiver associada a uma instância dessa outra entidade da qual ela depende, ou seja, se por ela é notiva, a instância à qual ela está relacionada, foi removida do popularidade, significa que a instância da entidade fraca também deve ser removida, ela não pode existir se a entidade da qual ela depende foi removida do meu banco de dados, por exemplo, a gente não pode ter um banco de dados, um dependente que não esteja relacionado a um cliente, certo? Ou seja, se um determinado cliente, por uma caspa, é removida do meu banco de dados, automaticamente todos os dependentes associados a ele também precisam ser removidos, esses dependentes não podem continuar existindo no banco de dados, se o dependente, se o cliente for removido, certo? As entidades que compõem o relacionamento são classificadas em dominantes ou subordinadas, ok? A entidade dominante é aquela que é independente, certo? E a entidade subordinada é justamente a entidade fraca, a entidade cuja instância, cuja suas instâncias dependem da instância da entidade dominante, como é que a gente representa uma entidade fraca, num diagramatidade relacionamento, na notação original do Pita Chen, as entidades fracas são descritas por meio de retâmbulos duos, ok? Então aqui a gente tá dizendo que a entidade dependente é uma entidade fraca que depende da entidade cliente que é a entidade dominante, lembrando do nosso último vídeo, que como isso aqui a gente tá dizendo que cada cliente pode ter vários dependentes e que cada dependente por sua vez está relacionado a um único cliente, ok? Então aqui a gente tem um relacionamento com o cardinal da D1 para muitos, e como é que a gente representa uma entidade fraca no BR model? No BR modelas, entidades fracas são descritas e vão formam um pouco diferente, certo? Elas são descritas por meio de um trascinho, ok? Um trascinho mais grosso, certo? Uma linha mais espessa, ok pessoal? Então essa linha que a mais espessa é indica que a entidade dependente é uma entidade fraca que depende da entidade impregada, certo? Bem, pessoal, por isso a gente termina a primeira parça de um modelo entidade relacionamento, eu sei que foram várias informações, mas o peça vocês que fiquem tranquilos porque nós ainda vamos fazer vários exercícios, a gente ainda vai praticar bastante para que esses conceitos fiquem claros na cabeça de vocês, então não se preocupe em se vocês não conseguiram absorver tudo apenas com esses vídeos, a gente ainda vai praticar bastante para isso, até lá pessoal, se curdem e fiquem bem.
