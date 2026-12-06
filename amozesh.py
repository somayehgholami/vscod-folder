class Employee:
    salary=30000
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def hello(self):
        return "hello"
emp1=Employee("mohamad",29)
emp2=Employee("dddd",63)
def hello():
    return "hi"
print(emp1.hello())
print (emp2.hello())
print(hello())
