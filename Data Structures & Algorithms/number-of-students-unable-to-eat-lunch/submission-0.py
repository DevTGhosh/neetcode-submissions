class ListNode:
    def __init__(self, val=None, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class MyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def addAtHead(self, val: int) -> None:

        if self.size == 0:
            self.head = ListNode(val)
            self.tail = self.head
        else:
            currNode = ListNode(val, self.head)
            self.head.prev = currNode
            self.head = currNode
        self.size += 1
        return None

    def addAtTail(self, val: int) -> None:
        if self.size == 0:
            self.head = ListNode(val)
            self.tail = self.head
        else:
            self.tail.next = ListNode(val, None, self.tail)
            self.tail = self.tail.next
        self.size += 1
        return None
    
    def deleteAtHead(self) -> None:
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
        if self.size > 1:
            self.head = self.head.next 
            self.head.prev = None
            self.size -= 1
        return None

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # create a linked list out of the students and sandwiches arrays 
        # make sure the linked list includes a head, tail, and next pointer values 
        # then go through the students linked list. if the head value matches the head value of sandwiches, then remove them both from the linked list by going to the next value 
        # update the head values for both the linked lists in that case 
        # if the values don't match, then move the head value to the next and take the current value and add it to the tail of that particular linked list 

        studentList = MyLinkedList()
        sandwichList = MyLinkedList()
        
        for i in students:
            studentList.addAtTail(i)
        for i in sandwiches:
            sandwichList.addAtTail(i)
        curr = studentList.head
        sandwichCurr = sandwichList.head
        mismatch = 0
        while curr and sandwichCurr:
            studentVal = curr.val
            sandwichVal = sandwichCurr.val
            if studentVal == sandwichVal:
                studentList.deleteAtHead()
                sandwichList.deleteAtHead()
                sandwichCurr = sandwichList.head
                mismatch = 0
            else:
                mismatch += 1
                if mismatch == studentList.size:
                    break
                else:
                    studentList.deleteAtHead()
                    studentList.addAtTail(studentVal)
            curr = studentList.head
        return mismatch
 
        