# 5. Operações de Atualização em Relações

- **curso:** IFPB — canal `1871064487`
- **msg_id:** `28`
- **capitulo no curso:** 4
- **modulos da grade que este video alimenta:** [12]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-06 23:42

> Texto original da mensagem: #F026 5. Operações de Atualização em Relações

4. O modelo relacional

---

Olá pessoal, a parte desse vídeo, eu vou começar a falar para vocês sobre operações de atualização em relações que são operações em que a gente modifica o estado corrente do banco de dados, certo? Vamos lá! Bem pessoal, o estado corrente do banco de dados pode ser modificado, ele pode ser atualizado pela execução de três operações. Incessão, a atualização com exclusão de tuplas, então sempre que a gente insere uma nova tupla no banco de dados, atualiza uma tupla que já existe, o excluí uma tupla que já estava já que está modificando o estado corrente do nosso banco de dados. E para exemplificar, como essas operações podem modificar, podem afetar o estado do banco de dados, eu vou usar as seguintes relações, como exemplo, tem aqui uma esquema de relação empregado com as columnas nome, CPF, cargo, NSS e código do departamento, onde o NSS é a chave primária e tem aqui também uma esquema de relação do departamento com duas columnas code de departamento em nome, em que código do departamento correspondem a chave primária. Vamos supor também que a esquema de relação empregado foi instanciado por meio de uma tabela empregado que ela atualmente é composta por essas quatro tuplas, uma tupla com empregados vão, uma tupla com empregados José, uma empregada Maria e o empregado Lucia. E vamos considerar também que o esquema de departamento foi instanciado no nosso banco de dados e a gente dá a tabela de departamento composta por três tuplas, o departamento de segurança, que é departamento um, o departamento de vendas, que é departamento dois e o departamento de recursos humanos, que é o departamento três, certo? Todos os exemplos que a gente vai ver nos próximos vídeos, pessoal, vão ser baseados nessas duas tabelas, ok? Muito bem, está pessoal, até o próximo vídeo e até lá se cuidem e fiquem bem.
