class Task:
    """
    Класс задачи.
    Поля:
    - title: заголовок задачи
    - is_done: флаг выполнения
    """

    def __init__(self, title: str) -> None:
        self.title = title
        self.is_done = False

    def mark_done(self) -> None:
        """Отметить задачу как выполненную."""
        self.is_done = True

    def mark_as_done(self) -> None:
        """
        Алиас для mark_done(), чтобы можно было вызывать task.mark_as_done().
        """
        self.mark_done()


class Project:
    """
    Класс проекта.
    Поля:
    - name: название проекта
    - tasks: список задач
    """

    def __init__(self, name: str) -> None:
        self.name = name
        self.tasks: list[Task] = []

    def add_task(self, task: Task) -> None:
        """
        Добавить готовую задачу в проект.
        Ожидает объект Task.
        """
        self.tasks.append(task)

    def show_tasks(self) -> None:
        """Напечатать все задачи проекта и их статус."""
        print(f"Проект: {self.name}")
        for task in self.tasks:
            status = "выполнена" if task.is_done else "не выполнена"
            print(f"- {task.title}: {status}")


class TaskManager:
    """
    Менеджер задач.
    Поля:
    - projects: список проектов
    """

    def __init__(self) -> None:
        self.projects: list[Project] = []

    def add_project(self, name: str) -> Project:
        project = Project(name=name)
        self.projects.append(project)
        return project


if __name__ == "__main__":
    # 1. Создаем проект
    my_project = Project("Вайб-кодинг")

    # 2. Создаем задачу
    task1 = Task("Поднять прану и газовать!")

    # 3. Добавляем задачу в проект
    my_project.add_task(task1)

    # 4. СРАЗУ ГОВОРИМ, ЧТО ВЫПОЛНЕНО
    task1.mark_as_done()

    # 5. И ВЫВОДИМ ТОЛЬКО ОДИН РАЗ ФИНАЛЬНЫЙ РЕЗУЛЬТАТ
    my_project.show_tasks()