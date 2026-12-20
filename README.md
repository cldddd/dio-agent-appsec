# 🛡️ DIO Agent AppSec

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em análise de vulnerabilidades: um mentor de cibersegurança que **pergunta o contexto antes de responder**.

Projeto do desafio de especialização do DIO Agent. Nenhum modelo foi treinado: o agente aprende pelo que está escrito em arquivos Markdown.

## A especialização e por quê

Um chat genérico, diante de "meu servidor está seguro?", costuma despejar uma lista de comandos. Um profissional de segurança faz o contrário: entende o contexto, avalia **impacto, probabilidade e severidade** e só então orienta a correção. A skill `vulnerability-analysis` ensina o agente a seguir esse roteiro, com regras defensivas (só laboratório, sem payloads prontos, foco em corrigir).

Escolhi **AppSec** porque o SQL Injection é um caso pequeno, claro e fácil de validar antes e depois da correção.

## O que foi criado ou alterado

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **novo** | Roteiro de 7 etapas que o agente segue |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **novo** | Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **novo** | Vulnerabilidade, ameaça, risco, tríade CIA, OWASP/CWE/MITRE e boas práticas |
| [`agent/persona.md`](agent/persona.md) | alterado | Seção "Modo segurança" |
| [`AGENTS.md`](AGENTS.md) | alterado | Skill na tabela e conhecimento na lista |
| [`lab/app_vulneravel.py`](lab/app_vulneravel.py) | **novo** | Login com SQL Injection, só para estudo |
| [`lab/app_corrigido.py`](lab/app_corrigido.py) | **novo** | O mesmo login com consulta parametrizada |

## Como rodar o agente no harness

1. Instale o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Baixe o projeto: `git clone https://github.com/cldddd/dio-agent-appsec.git`
3. **Abra o terminal dentro da pasta do projeto** e rode `hermes`. Aberto em outro lugar, ele não encontra os arquivos.
4. Teste:
   - "Atue como especialista em AppSec. Analise `lab/app_vulneravel.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."
   - Depois peça nova varredura em `lab/app_corrigido.py` para confirmar a mitigação.
   - Cenário: "Tenho um servidor Ubuntu de laboratório exposto na internet." O agente deve perguntar o contexto antes de sugerir comandos.

## Resultado do teste do código

Rodando os dois arquivos com a entrada `' OR '1'='1` na senha do usuário `admin`:

| Arquivo | Login normal | Senha errada | Entrada maliciosa |
|---------|--------------|--------------|-------------------|
| `app_vulneravel.py` | liberado | negado | **liberado** (falha) |
| `app_corrigido.py` | liberado | negado | negado (mitigado) |

## Evidências

As capturas ficam em [`prints/`](prints/LEIA-ME.md): análise do `app.py`, perguntas de contexto do agente e, como comparação, a mesma pergunta num chat genérico.

## A melhoria escolhida

**Formato fixo de análise**: toda análise sai com a mesma tabela de impacto, probabilidade e severidade (etapa 4 da skill), para comparar casos diferentes. Próximos passos: uma skill de testes de segurança e a revisão de cada alteração antes da produção (DevSecOps).

## Aviso

Todo teste usa apenas código e servidores meus, de laboratório. Nunca teste sistemas de terceiros sem autorização.

---

# Base: DIO Agent


> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código ou servidor de laboratório: contexto, impacto, probabilidade, severidade e correção | "Analise o lab/app_vulneravel.py como especialista em AppSec." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe (DIO e segurança)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/                     Apps de laboratório: vulnerável e corrigido
├── prints/                  Evidências (capturas de tela)
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
