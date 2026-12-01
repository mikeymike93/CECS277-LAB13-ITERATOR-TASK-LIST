class Task:
    """
    Represents an individual task in our task list.

    Attributes:
        _name(str): The name of the task
        _due_date(str): The task's due date
        _priority(int): The task's priority level
        _completed(bool): Whether the task is completed
    """

    def __init__(self, name, date, priority):
        """
        Initializes the task's name, due date and priority
        """
        # initialize the task's attributes
        self._name = name
        self._due_date = date
        self._priority = priority

        # all new tasks start as incomplete
        self._completed = False

    @property
    def name(self):
        """
        Return the task's name
        """
        return self._name

    @property
    def due_date(self):
        """
        Return the task's due date
        """
        return self._due_date

    @property
    def priority(self):
        """
        Return the task's priority
        """
        return self._priority

    @property
    def completed(self):
        """
        Return the task's completion status
        """
        return self._completed

    def __str__(self):
        """
        Return the task in a string to display to the user
        """
        # check if the task has been completed
        if self._completed:
            status = "X"
        else:
            status = " "

        # convert the priority number into its description
        if self._priority == 1:
            priority = "High"
        elif self._priority == 2:
            priority = "Med"
        else:
            priority = "Low"

        # return the formatted task
        return f"[{status}] {self._name} - Due: {self._due_date} - Priority: {priority}"

    def __repr__(self):
        """
        Return the task in the format used to save to the file
        """
        # separate each value with a comma
        return f"{self._name},{self._due_date},{self._priority}"

    def complete_task(self):
        """
        Mark the task as completed
        """
        self._completed = True