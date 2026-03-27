class Prisoner:
    _name: str
    _sentence: int
    _number: int

    def __init__(self, name: str, sentence: int, number: int):
        self._name = name
        self._sentence = sentence
        self._number = number

    def __str__(self):
        return f"{self._name} - {self._sentence} years (ID: {self._number})"


class Box:
    _number: int

    def __init__(self, number: int):
        self._number = number

    def __str__(self):
        return f"Box {self._number}"
