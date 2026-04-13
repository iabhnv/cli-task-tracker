import sys
import json
import os
from datetime import datetime, timezone

FILE_NAME = 'task.json'


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    with open(FILE_NAME, 'w') as f:
        json.dump(tasks, f, indent=4)


def current_time():
    return datetime.now(timezone.utc).isoformat()


def add_task(description):
    tasks = load_tasks()
    task_id = 1 if not tasks else tasks[-1]['id'] + 1

    task = {
        'id': task_id,
        'description': description,  # fixed typo
        'status': 'todo',
        'createdAt': current_time(),
        'updatedAt': current_time()
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f'Task added successfully (ID: {task_id})')


def update_task(id, description):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == id:
            task['description'] = description
            task['updatedAt'] = current_time()
            save_tasks(tasks)
            print('Task updated successfully')
            return
    print('Task not found')


def delete_tasks(id):
    tasks = load_tasks()
    new_tasks = [task for task in tasks if task['id'] != id]

    if len(tasks) == len(new_tasks):
        print('Task not found')
        return

    save_tasks(new_tasks)
    print('Task deleted successfully')


def mark_status(id, status):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == id:
            task['status'] = status
            task['updatedAt'] = current_time()
            save_tasks(tasks)
            print(f"{task['description']} : {task['status']}")  # fixed quotes
            return
    print('Task not found')


def list_tasks(filter=None):
    tasks = load_tasks()

    if filter:
        tasks = [task for task in tasks if task['status'] == filter]

    if not tasks:
        print('No tasks found')
        return

    for task in tasks:
        print(f"[{task['id']}] {task['description']} - {task['status']}")


def main():
    args = sys.argv

    if len(args) < 2:
        print('Usage: task-cli <command>')
        return

    command = args[1]

    match command:
        case 'add':
            add_task(args[2])

        case 'update':
            update_task(int(args[2]), args[3])  # fixed

        case 'delete':
            delete_tasks(int(args[2]))  # fixed

        case 'mark-in-progress':
            mark_status(int(args[2]), 'in-progress')  # fixed

        case 'mark-done':
            mark_status(int(args[2]), 'done')  # fixed

        case 'list':
            filter_status = args[2] if len(args) > 2 else None
            list_tasks(filter_status)

        case _:
            print('Unknown command')


if __name__ == "__main__":
    main()