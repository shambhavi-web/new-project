class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
class LinkedList:
    def __init__(self):
        self.head=None
#         self.next=None
           
def insertAtPosition(self,value,position):
    newNode=Node(value)
    if position==0:
        newNode.next=self.head
        self.head=newNode
    
    curr=self.head
    count=0
    while curr is not None and count<position-1:
        prev_node=curr
        curr=curr.next
        count+=1
        prev_node.next=newNode
        newNode.next=curr    
        # ////////////

ll=LinkedList()












