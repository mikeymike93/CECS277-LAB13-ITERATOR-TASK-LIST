# Group 16
# Michael Sena and Andrew Arroyos
# Date: 12/1/2026
#Lab ASsignment 13 - This program allows the user to view/add and complete tasks
#We use the iterator pattern to display tasks in their original order by due date or by priority
#Incomplete tasks are saved when the user quits.

import check_input
from tasklist import Tasklist

def main():
    """
    Run the task list program until the user chooses to save and quit
    """
    # create the Tasklist object and read the tasks from the file
    tasklist = Tasklist("tasklist.txt")

    while True:

        # display the menu options
        print("\n1. View all tasks")
        print("2. View tasks by deadline")
        print("3. View tasks by priority")
        print("4. Add task")
        print("5. Mark task complete")
        print("6. Save and quit")

        choice = check_input.get_int_range("> ", 1, 6)

        # display all tasks in their original order
        if choice == 1:
            for task in tasklist:
                print(task)

        # display incomplete tasks by due date
        elif choice == 2:
            for task in tasklist.deadline_iterator():
                print(task)

        # display incomplete tasks by priority
        elif choice == 3:
            for task in tasklist.priority_iterator():
                print(task)

        # get the information for a new task
        elif choice == 4:
            name = input("Enter task name: ")

            print("Enter task date:")
            month = check_input.get_int_range("Enter month: ", 1, 12)
            day = check_input.get_int_range("Enter day: ", 1, 31)
            year = check_input.get_int_range("Enter year: ", 2000, 2100)

            # format the date with leading zeros for month and day
            date = f"{month:02d}/{day:02d}/{year}"

            priority = check_input.get_int_range(
                "Enter priority (1 = High, 2 = Med, 3 = Low): ", 1, 3
            )

            # create and add the new task to our list
            tasklist.add_task(name, date, priority)

        # allow the user to mark a task as completed
        elif choice == 5:

            # check if there are any tasks to complete
            if len(tasklist) == 0:
                print("There are no tasks.")
                continue

            # display all tasks with their task numbers
            number = 1
            for task in tasklist:
                print(f"{number}. {task}")
                number += 1

            index = check_input.get_int_range(
                "Enter task number to complete: ", 1, len(tasklist)
            )

            # subtract 1 because list indexes start at 0
            tasklist.mark_complete(index - 1)

        # save the remaining incomplete tasks and exit
        elif choice == 6:
            print("Saving file...")
            tasklist.save_file("tasklist.txt")
            print("Quitting program.")
            break


main()