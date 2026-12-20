# Fundamentos de segurança da informação

Contexto para o agente analisar vulnerabilidades com vocabulário correto e consistente.

## Conceitos-chave

- **Vulnerabilidade**: uma fraqueza em código, configuração ou processo que pode ser explorada. Ex.: uma consulta SQL montada juntando texto digitado.
- **Ameaça**: algo ou alguém que pode explorar a fraqueza (uma pessoa mal-intencionada, um malware, até um erro humano).
- **Risco**: a chance de a ameaça explorar a vulnerabilidade, combinada com o dano que isso causaria. Risco = probabilidade × impacto.
- **Exploração**: o ato de aproveitar a vulnerabilidade.
- **Mitigação**: o que reduz o risco (corrigir, isolar, monitorar). Mitigar não é o mesmo que eliminar.

Analogia: uma janela sem trava é a vulnerabilidade; o ladrão, a ameaça; a chance de ele entrar e o que ele levaria, o risco.

## A tríade CIA

| Pilar | Pergunta | Exemplo de violação |
|-------|----------|---------------------|
| **Confidencialidade** | Só quem deve vê? | vazamento de dados de clientes |
| **Integridade** | Os dados continuam corretos? | alteração indevida de um saldo |
| **Disponibilidade** | O serviço está de pé quando preciso? | sistema derrubado por sobrecarga |

Ao avaliar o impacto, diga **qual pilar** é afetado.

## Impacto, probabilidade e severidade

- **Impacto**: o dano se acontecer. Depende de que dados e serviços estão em jogo.
- **Probabilidade**: facilidade e chance de exploração. Depende de exposição (internet ou rede interna), de quem tem acesso e da dificuldade técnica.
- **Severidade**: a prioridade final, combinando os dois, **no contexto**. Escala usada aqui: Baixo, Médio, Alto.

O mesmo SQL Injection é mais severo num sistema exposto com dados reais do que num laboratório local sem dados.

## Referências para classificar

- **OWASP Top 10**: as categorias mais comuns de falhas em aplicações web (ex.: Injection, Broken Access Control).
- **CWE**: catálogo de tipos de fraqueza (ex.: CWE-89 para SQL Injection).
- **MITRE ATT&CK**: catálogo de técnicas de atacantes (ex.: T1190, exploração de aplicação exposta ao público).
- **CVE / CVSS**: identificador de vulnerabilidades conhecidas e a nota de gravidade delas.

Em caso de dúvida sobre um código, o agente consulta o site oficial em vez de chutar.

## Boas práticas

- **Consultas parametrizadas** em vez de montar SQL com texto concatenado.
- **Validar entrada** e tratar tudo que vem de fora como não confiável.
- **Privilégio mínimo**: cada conta e serviço com só o acesso de que precisa.
- **Defesa em camadas**: nenhuma proteção sozinha basta.
- **Segredos fora do código**: senhas e chaves em variáveis de ambiente ou cofres.
- **Senhas com hash forte e salt** (bcrypt, argon2), nunca em texto puro.
- **Atualizar** sistemas e dependências.
- **Reduzir a superfície de ataque**: desligar serviços e portas que não são usados.
- **Mensagens de erro genéricas** para o usuário, detalhes só no log.
- **Registrar e monitorar** eventos de segurança.
- **Revisar a segurança em cada alteração**, antes de ir para produção (DevSecOps).

## Ética e legalidade

Testes de segurança só em sistemas próprios ou com autorização escrita. Testar sistema de terceiros sem permissão é crime. O laboratório do estudante é o lugar certo para aprender.
