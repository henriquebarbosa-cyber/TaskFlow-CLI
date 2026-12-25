"""TaskFlow CLI: gerenciador de tarefas para o terminal."""

import json
import os

PENDENTE = "pendente"
CONCLUIDA = "concluída"

# O arquivo fica na mesma pasta do main.py.
ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tarefas.json")


def carregar_tarefas():
    """Lê as tarefas salvas. Sem arquivo, começa com a lista vazia."""
    try:
        with open(ARQUIVO, encoding="utf-8") as arquivo:
            tarefas = json.load(arquivo)
    except FileNotFoundError:
        return []

    if not isinstance(tarefas, list) or not all(tarefa_valida(t) for t in tarefas):
        raise ValueError("conteúdo inesperado")
    return tarefas


def tarefa_valida(tarefa):
    """Confere se um item do arquivo tem o formato de uma tarefa."""
    return (
        isinstance(tarefa, dict)
        and isinstance(tarefa.get("identificador"), int)
        and isinstance(tarefa.get("descricao"), str)
        and tarefa.get("status") in (PENDENTE, CONCLUIDA)
    )


def salvar_tarefas(tarefas):
    """Grava em um arquivo temporário e só depois substitui o original."""
    temporario = ARQUIVO + ".tmp"
    try:
        with open(temporario, "w", encoding="utf-8") as arquivo:
            json.dump(tarefas, arquivo, ensure_ascii=False, indent=2)
        os.replace(temporario, ARQUIVO)
    except OSError as erro:
        print(f"Atenção: não foi possível salvar ({erro}).")


def mostrar_menu():
    """Exibe as opções."""
    print("\n=== TaskFlow CLI ===")
    print("1. Cadastrar tarefa")
    print("2. Listar todas as tarefas")
    print("3. Concluir tarefa")
    print("4. Mostrar tarefas pendentes")
    print("5. Sair")


def exibir_tarefa(tarefa):
    """Mostra uma tarefa formatada."""
    print(f"{tarefa['identificador']}. {tarefa['descricao']} [{tarefa['status']}]")


def cadastrar_tarefa(tarefas):
    """Lê, valida, guarda e salva uma nova tarefa."""
    descricao = input("Descrição da tarefa: ").strip()

    if not any(c.isprintable() and not c.isspace() for c in descricao):
        print("A descrição não pode ser vazia.")
        return

    tarefas.append({
        "identificador": len(tarefas) + 1,
        "descricao": descricao,
        "status": PENDENTE,
    })
    salvar_tarefas(tarefas)
    print("Tarefa cadastrada!")


def listar_tarefas(tarefas):
    """Mostra todas as tarefas."""
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for tarefa in tarefas:
        exibir_tarefa(tarefa)


def filtrar_pendentes(tarefas):
    """Devolve só as tarefas pendentes."""
    return [tarefa for tarefa in tarefas if tarefa["status"] == PENDENTE]


def listar_pendentes(tarefas):
    """Mostra as tarefas pendentes."""
    pendentes = filtrar_pendentes(tarefas)

    if not pendentes:
        print("Nenhuma tarefa pendente.")
        return

    for tarefa in pendentes:
        exibir_tarefa(tarefa)


def buscar_tarefa(tarefas, identificador):
    """Procura uma tarefa pelo número."""
    for tarefa in tarefas:
        if tarefa["identificador"] == identificador:
            return tarefa
    return None


def concluir_tarefa(tarefas):
    """Pede o número de uma tarefa e a marca como concluída."""
    if not filtrar_pendentes(tarefas):
        print("Não há tarefas pendentes para concluir.")
        return

    listar_tarefas(tarefas)
    entrada = input("Número da tarefa (Enter para cancelar): ").strip()

    if not entrada:
        print("Operação cancelada.")
        return

    try:
        identificador = int(entrada)
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
        return

    tarefa = buscar_tarefa(tarefas, identificador)

    if tarefa is None:
        print("Tarefa não encontrada.")
    elif tarefa["status"] == CONCLUIDA:
        print("Essa tarefa já está concluída.")
    else:
        tarefa["status"] = CONCLUIDA
        salvar_tarefas(tarefas)
        print("Tarefa concluída!")


def principal():
    """Carrega as tarefas e controla o menu."""
    try:
        tarefas = carregar_tarefas()
    except (OSError, ValueError) as erro:
        print(f"Não foi possível ler {ARQUIVO}: {erro}")
        print("O arquivo não foi alterado. Corrija ou renomeie-o e tente de novo.")
        return

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas)
        elif opcao == "3":
            concluir_tarefa(tarefas)
        elif opcao == "4":
            listar_pendentes(tarefas)
        elif opcao == "5":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Digite um número de 1 a 5.")


if __name__ == "__main__":
    try:
        principal()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma encerrado. Até logo!")