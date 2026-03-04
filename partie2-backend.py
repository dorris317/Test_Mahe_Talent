from typing import List


class Task:
    def __init__(self, name: str, project: str, priority: int,
                 is_blocked: bool = False, block_reason: str | None = None):
        self.name = name
        self.project = project
        self.priority = priority
        self.is_blocked = is_blocked
        self.block_reason = block_reason

    def mark_as_blocked(self, is_blocked: bool, block_reason: str | None = None) -> None:
        if is_blocked:
            if not block_reason or not str(block_reason).strip():
                raise ValueError(
                    "block_reason ne doit être ni vide, ni composée uniquement d'espaces."
                )
            self.is_blocked = True
            self.block_reason = str(block_reason).strip()
        else:
            self.is_blocked = False
            self.block_reason = None


def blocked_tasks_sorted(tasks: List[Task]) -> List[Task]:
    if not isinstance(tasks, list):
        raise TypeError("Le paramètre 'tasks' doit être une liste par priorité croissante,  égale et par ordre alphabétique")
    blocked = []
    for task in tasks:
        if task.is_blocked:
            blocked.append(task)
    blocked.sort(key=lambda t: (t.priority, t.name))
    return blocked


if __name__ == "__main__":
    tasks = [
        Task("Configurer le serveur", "Implementation Client A", 1, True, "En attente des acces"),
        Task("Rediger la documentation", "Projet interne", 3, True, "Manque d'information"),
        Task("Mettre à jour le schéma de données", "Implementation Client B", 2, False),
        Task("Tests unitaires", "Implementation Client A", 1, True, "Bug critique a fixer"),
        Task("Deploiement en production", "Implementation Client B", 2, True, "Autorisation manquante"),
    ]

    print("Les tâches bloquées triées")
    result = blocked_tasks_sorted(tasks)
    for t in result:
        print("- {} | Priorite {} | {}".format(t.name, t.priority, t.block_reason))

    print("\n Test validation du fonction mark_as_blocked")
    try:
        task_test = tasks[2]
        task_test.mark_as_blocked(True, "Décision métier en attente")
        print("Succès : {} marquée bloquée.".format(task_test.name))

        task_test.mark_as_blocked(True, "   ")
    except ValueError as e:
        print("Erreur attendue (validation OK) : {}".format(e))