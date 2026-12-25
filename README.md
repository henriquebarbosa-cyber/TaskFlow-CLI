# TaskFlow CLI 🚀

> Um gerenciador de tarefas pro terminal feito na vibe de **brincadeira**.  
> Nada de frameworks fancy, nada de Docker, nada de microserviços.  
> Só Python puro, um JSON e a boa vontade de organizar a vida (ou pelo menos tentar).

Projeto de **vibe coding** — daqueles que você faz só pelo prazer de ver o código rodando no terminal e sentir que está sendo produtivo.

---

## O que ele faz?

Um menu simples e direto:

1. **Cadastrar tarefa**
2. **Listar todas as tarefas**
3. **Concluir tarefa**
4. **Mostrar só as pendentes**
5. **Sair**

As tarefas ficam salvas em um arquivo `tarefas.json` na mesma pasta do script.  
Simples assim.

---

## Como rodar

```bash
python main.py
```

(ou o nome que você der pro arquivo)

Não precisa instalar nada. Só Python 3.

---

## Requisitos

- Python 3.x
- Vontade de listar tarefas que você provavelmente não vai concluir

---

## Como funciona por baixo

- As tarefas são salvas em JSON
- Cada tarefa tem: `identificador`, `descricao` e `status` (`pendente` ou `concluída`)
- Salvamento atômico (escreve em arquivo temporário e só depois substitui)
- Validação básica pra não quebrar o arquivo

Nada de banco de dados. Nada de API. Só vibe.

---

## Exemplo de uso

```
=== TaskFlow CLI ===
1. Cadastrar tarefa
2. Listar todas as tarefas
3. Concluir tarefa
4. Mostrar tarefas pendentes
5. Sair
Escolha uma opção: 1
Descrição da tarefa: Parar de procrastinar
Tarefa cadastrada!
```

---

## Por que existe esse projeto?

Porque às vezes a gente só quer abrir o terminal, digitar umas linhas e sentir que está construindo algo.  
Mesmo que seja “só” um to-do list.

Feito com ☕ e vibe coding.

---

## Licença

Faça o que quiser. É brincadeira mesmo.
