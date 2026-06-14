class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def add(self, data):
        self.next = Node(data)


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        if self.front is None:
            self.front = Node(data)
            self.rear = self.front
        else:
            self.rear.next = Node(data)
            self.rear = self.rear.next

    def dequeue(self):
        if self.front is None:
            return None
        elif self.front == self.rear:
            dequeued = self.front.data
            self.front = None
            self.rear = None
            return dequeued
        else:
            dequeued = self.front.data
            self.front = self.front.next
            return dequeued

    def odstran_podla_kodu(self, kod_objednavky):
        if self.front is None:
            return None

        if self.front.data.kod == kod_objednavky:
            odstraneny = self.front.data
            self.front = self.front.next
            if self.front is None:
                self.rear = None
            return odstraneny

        current = self.front
        while current.next is not None:
            if current.next.data.kod == kod_objednavky:
                odstraneny = current.next.data
                current.next = current.next.next
                if current.next is None:
                    self.rear = current
                return odstraneny
            current = current.next

        return None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        newNode = Node(value)
        newNode.next = self.top
        self.top = newNode

    def isEmpty(self):
        return self.top is None

    def pop(self):
        if self.isEmpty():
            return None
        else:
            temp = self.top.data
            self.top = self.top.next
            return temp

    def peek(self):
        if self.isEmpty():
            return None
        else:
            return self.top.data