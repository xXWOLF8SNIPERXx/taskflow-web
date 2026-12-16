def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")
    tasks.append(title.strip())
    return tasks

def count_tasks(tasks):
    return len(tasks)

def remove_task(tasks, title):
    if title not in tasks:
        return False
    tasks.remove(title)
    return True

def clear_tasks(tasks):
    tasks.clear()
    return tasks

def search_tasks(tasks, keyword):
    clean_keyword = keyword.strip().lower()
    if not clean_keyword:
        return list(tasks)
    return [t for t in tasks if clean_keyword in t.lower()]