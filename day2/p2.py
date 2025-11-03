class customRange: 
    def __init__(self, start, stop=None, step=1):
        if stop is None:
          stop = start
          start = 0
        self.start = start 
        self.stop = stop
        self.step = step
        self.current = start
    def __iter__(self):
       return self
    
    def __next__(self):
       if (self.step >0 and self.current >= self.stop) or (self.step <0 and self.current <= self.stop):
          raise StopIteration
       

       value = self.current
       self.current += self.step
       return value
    
    def reset(self):
       self.current = self.start

class EvenNumbers(customRange):
   def __init__(self, start, stop):
       super().__init__(start,stop, 1)
       if self.start % 2 != 0:
          self.start += 1
          self.current = self.start
       def __next__(self):
        
        if self.current >= self.stop:
            raise StopIteration

        value = self.current
        self.current += 2  
        return value
       
 


print("Custom Range 0 to 10:")
for num in customRange(10):
    print(num, end=" ")
print("\n\nCustom Range 5 to 15, step 2:")
for num in customRange(5, 15, 2):
    print(num, end=" ")
    print("Custom Range 0 to 10:")
for num in customRange(10):
    print(num, end=" ")

print("\n\nCustom Range 5 to 15, step 2:")
for num in customRange(5, 15, 2):
    print(num, end=" ")

print("\n\nCustom Range 10 to 0, step -2:")
for num in customRange(10, 0, -2):
    print(num, end=" ")

print("\n\nFloat step - 0 to 2, step 0.5:")
for num in customRange(0, 2, 0.5):
    print(num, end=" ")

print("\n\nEven Numbers 1 to 20:")
for num in EvenNumbers(1, 20):
    print(num, end=" ")

print("\n\nTest Reset:")
my_range = customRange(3)
for num in my_range:
    print(num, end=" ")
print()
my_range.reset()
for num in my_range:
    print(num, end=" ")
