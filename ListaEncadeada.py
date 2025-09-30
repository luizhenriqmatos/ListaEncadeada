# Crie duas listas encadeadas: uma contendo um ciclo e a outra sem ciclo. Em seguida, implemente uma função que detecta se uma lista encadeada possui um ciclo. Certifique-se de que cada lista tneha um metodo detect_cycle que identifique se ela tem um ciclo. Chame detect_cycle em cada lista. 

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.visited = False  # Atributo para marcar se o nó foi visitado
class LinkedList:
    def __init__(self):
        self.head = None
    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node
    def create_cycle(self):
        if not self.head:
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = self.head  # Cria um ciclo ligando o último nó ao primeiro
    def detect_cycle(self):
        current = self.head
        while current:
            if current.visited:  # Se o nó já foi visitado, há um ciclo
                return True
            current.visited = True  # Marca o nó como visitado
            current = current.next
        return False  # Se chegar ao final da lista, não há ciclo
    
# Lista sem ciclo
lista_sem_ciclo = LinkedList()
for i in range(1, 6):
    lista_sem_ciclo.append(i)
print("Lista sem ciclo tem ciclo?", lista_sem_ciclo.detect_cycle()) 

