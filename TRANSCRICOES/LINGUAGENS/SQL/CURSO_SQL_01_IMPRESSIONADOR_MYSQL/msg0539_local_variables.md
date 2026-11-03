# Local variables

- **curso:** I — canal `2144844308`
- **msg_id:** `539`
- **capitulo no curso:** 44
- **modulos da grade que este video alimenta:** [10]
- **origem:** transcrito por 36_transcrever_modulos.py
- **transcrito em:** 2026-10-06 11:54

> Texto original da mensagem: #F537 ext1

44. [MySQL] Functions e Stored Procedures
=8. Local variables

---

Fala pessoal, nessa aula eu vou rapidamente lembrar sobre variáveis que a gente tinha comentado lá no modo do básico de variáveis, aqui eu vou resgatar essa ideia porque as variáveis vão ser interessantes para a gente também enquanto a gente trabalhar com Functions e Story Procedures. Então tinha comentado com vocês lá no modo do básico de variáveis que existem níveis de escupo, em que as variáveis existem. Então a gente tem basicamente dois níveis de escupo, dois tipos de variáveis que vão ser user-define de variables e as local variables, as user-define de variables a gente aprendeu lá nesse modo do básico de variáveis e agora é legal a gente prestar atenção nessas local variables que vão ser as variáveis internas, as Functions ou Story Procedures, então essas local variables aqui vão ser usadas dentro de Functions e Story Procedures. Bom, a maneira de criar e declarar variáveis dentro dessas funções e procedimentos, elas estão exemplificadas aqui, então a gente pode criar variáveis locais em um procedimento ou função usando uma declaração declarada dentro de um bloco beginner. Essa variável vai poder ser criada e inicializado com o valor que a gente quiser. E um detalhe importante é que essas variáveis elas ficam disponíveis apenas dentro do bloco onde elas foram criadas. Então uma variável que eu criar dentro de uma Function ou que eu criar dentro de uma Procedure não existe fora daquela Function ou fora daquela Procedure, a parte do momento que eu termino de executar uma função ou termino de executar uma Procedure, aquelas variáveis se perdem ao contrário lá daquelas user-define de variables. Bom, então mostrando aqui um exemplo nessa a gente tiver uma Function ali, a gente vai ter lá nossa Function dentro do bloco Begin, antes a gente vai poder declarar as nossas variáveis utilizando o comando Declare muito parecido lá como a gente já viu no curso de SQL Server, então vou utilizar o Declare, o nome da variável e aqui também qual que vai ser o tipo dela. E para acetar o valor dessas variáveis a gente vai fazer dessa forma aqui, também como a gente já tinha visto lá nas variáveis básicas as user-define de variables, na verdade, no modelo de variáveis básicos, com as user-define de variables. Então a estrutura ali vai ser bem semelhante tanto na Function quanto na Procedure. Então é importante se entender aí que esse escopo aqui de Procedures e de Functions, as variáveis criadas aqui elas vão estar um disponíveis dentro desse bloco, elas nunca estarão disponíveis fora, tá bom? Então a ideia aí que na próxima aula a gente já utiliza ali a decolaração de variáveis para criar algumas Procedures mais avançadas, perfeito? Então é isso, espero que tenha ficado claro, um grande abraço, a gente se vê na próxima aula.
