# Last updated: 12/29/2026, 10:32:11 AM
1class MyQueue(object):
2
3    def __init__(self):
4        self.stack1=[]
5        self.stack2=[]
6
7    def push(self, x):
8        self.stack1.append(x)
9        
10
11    def pop(self):
12        self.peek()
13        return self.stack2.pop()
14
15    def peek(self):
16        if not self.stack2:
17            while self.stack1:
18                self.stack2.append(self.stack1.pop())
19        return self.stack2[-1]
20
21    def empty(self):
22        return not self.stack1 and not self.stack2
23        
24
25
26# Your MyQueue object will be instantiated and called as such:
27# obj = MyQueue()
28# obj.push(x)
29# param_2 = obj.pop()
30# param_3 = obj.peek()
31# param_4 = obj.empty()