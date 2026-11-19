#importando clase Node
from s02t0201_linked_list import node 

#creando la clase de una lista enlazada
class SinglyLinkedList:
    # constructor 
    def __init__ (self):
        self.head = None
        self.tail=None
        self.size = 0

    #metodo de insercion de Nodo en la lista 
    def append(self , date):
        #creo el nodo 
        new_node = node(date)

        if self.tail:
            self.tail.nex=new_node
            self.tail= new_node
            # si no hay tail
        else :
            self.tail = new_node
            self.head = new_node   
         # se incrementa size en 1
            self.size += 1

        # insertando en posicion intermedia
        # [A->B->C] 04
        #  [1 2 3]
        #SIZE=3
        def appen_at_location(self,data,index):
            if index < 1 or index > self.size +1:
             raise IndexError(f"indice{index} fuera de rango")
            
            # Crear un nuevo nodo 
            new_node = Node(date)

            # insertar al inicio 
            if index == 1:
               new_node.nex = self.head
               self.head = new_node
               if self.tail == None:
                  self.tail = new_node
               # incremento en 1 el tamaño 
               self.size += 1
               
         #creando variables de control 
         #para las instancias intermedias
        current = self.head
        prev = None 
        position = 1
        # traversal (recorrido)
        while current is not None and position < index:
           prev = current
           current = current.next
           position += 1
          # llegando a la posicion 
          # # estoy en la fila ?
          if current is None: 
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return 
        #si llegamos a una posicion intermedia

   # 1 creo funcion principal 
    def main ():
    # creando una instancia de una lista enlaza 
     my_list = SinglyLinkedList()
    # agregando elementos a la lista 
    my_lista.append(30)         
    my_lista.append(59)
    my_lista.append(80)