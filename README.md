# CLI Task Tracker
Task tracker is a project used to track and manage your tasks. In this task, you will build a simple command line interface (CLI) to track what you need to do, what you have done, and what you are currently working on

## The list of commands and their usage is given below:

### Adding a new task
task-cli add "Buy groceries"
### Updating and deleting tasks
task-cli update 1 "Buy groceries and cook dinner"

task-cli delete 1
### Marking a task as in progress or done
task-cli mark-in-progress 1

task-cli mark-done 1

### Listing all tasks
task-cli list
### Listing tasks by status
task-cli list done

task-cli list todo

task-cli list in-progress
