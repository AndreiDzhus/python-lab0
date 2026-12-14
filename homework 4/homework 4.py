class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0
    def append(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            self.tail.next=new_node
            self.tail=new_node
        self.size+=1
    def prepend(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            new_node.next=self.head
            self.head=new_node
        self.size+=1
    def pop_first(self):
        if self.head is None:
            raise IndexError("pop_first from empty linked list")
        removed_data=self.head.data
        self.head=self.head.next
        self.size-=1
        if self.head is None:
            self.tail=None
        return removed_data
    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty linked list")
        removed_data=self.tail.data
        if self.head is self.tail:
            self.head=None
            self.tail=None
        else:
            current=self.head
            while current.next is not self.tail:
                current=current.next
            current.next=None
            self.tail=current
        self.size-=1
        return removed_data
    def to_list(self):
        result=[]
        current=self.head
        while current is not None:
            result.append(current.data)
            current=current.next
        return result
    def __len__(self):
        return self.size
    def __str__(self):
        if self.head is None:
            return ""
        result=str(self.head.data)
        current=self.head.next
        while current is not None:
            result+=" -> "+str(current.data)
            current=current.next
        return result
if __name__=="__main__":
    linked_list=LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(40)
    linked_list.pop()
    print(f"Linked list: {linked_list} (довжина: {len(linked_list)})")