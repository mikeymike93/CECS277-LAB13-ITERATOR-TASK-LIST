from task import Task

class Tasklist:
    """
    Manages a list of Task objects and allows the user
    to view, add and complete tasks.

    Attributes:
        _tasklist(list): A list containing Task objects
        _i(int): The current position of the iterator
    """

    def __init__(self, filename):
        """
        Read the tasks from the file and store them as Task objects
        """
        self._tasklist = []

        # open the file and read each task
        with open(filename, "r") as file:
            for line in file:

                # separate the name, due date and priority
                name, date, priority = line.strip().split(",")

                # create a Task object and add it to the list
                task = Task(name, date, int(priority))
                self._tasklist.append(task)

    def __iter__(self):
        """
        Initialize the iterator and return itself
        """
        # start at the beginning of the list
        self._i = 0
        return self

    def __next__(self):
        """
        Return the next task in the list
        """
        # stop once we reach the end of the list
        if self._i >= len(self._tasklist):
            raise StopIteration

        # get the current task and move to the next position
        task = self._tasklist[self._i]
        self._i += 1

        return task

    def __len__(self):
        """
        Return the number of tasks in the list
        """
        return len(self._tasklist)

    def add_task(self, name, date, priority):
        """
        Create a new task and add it to the list
        """
        task = Task(name, date, priority)
        self._tasklist.append(task)

    def mark_complete(self, index):
        """
        Mark the selected task as completed
        """
        self._tasklist[index].complete_task()

    def save_file(self, filename):
        """
        Save all remaining incomplete tasks back to the file
        """
        # open the file in write mode to overwrite the old contents
        with open(filename, "w") as file:

            # only save tasks that haven't been completed
            for task in self._tasklist:
                if not task.completed:
                    file.write(repr(task) + "\n")

    def deadline_iterator(self):
        """
        Return an iterator that sorts tasks by their due date
        """
        return DeadlineIterator(self._tasklist)

    def priority_iterator(self):
        """
        Return an iterator that sorts tasks by their priority
        """
        return PriorityIterator(self._tasklist)

class DeadlineIterator:
    """
    Iterates through incomplete tasks in order of their due dates.

    Attributes:
        _tasklist(list): A list of incomplete tasks sorted by due date
        _i(int): The current position of the iterator
    """

    def __init__(self, tasks):
        """
        Create a list of incomplete tasks and sort them by due date
        """
        self._tasklist = []

        # add only incomplete tasks to our list
        for task in tasks:
            if not task.completed:
                self._tasklist.append(task)

        # sort the tasks by due date and then by name
        self._tasklist.sort(key=self.by_due_date)

    def __iter__(self):
        """
        Initialize the iterator and return itself
        """
        self._i = 0
        return self

    def __next__(self):
        """
        Return the next task in order of its due date
        """
        # stop once we reach the end of the list
        if self._i >= len(self._tasklist):
            raise StopIteration

        # get the current task and increment the counter
        task = self._tasklist[self._i]
        self._i += 1

        return task

    def by_due_date(self, task):
        """
        Return a tuple to compare tasks by year, month, day and name
        """
        # separate the due date into individual values
        month, day, year = task.due_date.split("/")

        # return the values in the order we want to compare them
        return (year, month, day, task.name)

class PriorityIterator:
    """
    Iterates through incomplete tasks in order of their priority.

    Attributes:
        _tasklist(list): A list of incomplete tasks sorted by priority
        _i(int): The current position of the iterator
    """

    def __init__(self, tasks):
        """
        Create a list of incomplete tasks and sort them by priority
        """
        self._tasklist = []

        # add only incomplete tasks to our list
        for task in tasks:
            if not task.completed:
                self._tasklist.append(task)

        # sort the tasks by priority and then by name
        self._tasklist.sort(key=self.by_priority)

    def __iter__(self):
        """
        Initialize the iterator and return itself
        """
        self._i = 0
        return self

    def __next__(self):
        """
        Return the next task in order of its priority
        """
        # stop once we reach the end of the list
        if self._i >= len(self._tasklist):
            raise StopIteration

        # get the current task and increment the counter
        task = self._tasklist[self._i]
        self._i += 1

        return task

    def by_priority(self, task):
        """
        Return a tuple to compare tasks by priority and name
        """
        return (task.priority, task.name)