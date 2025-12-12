import ctypes


class Array:
    def __init__(self, size):
        self._capacity = max(8, size * 2) 
        array_data_type = ctypes.py_object * self._capacity
        self.memory = array_data_type()


        self.size = 0 # Number of used slots
        for i in range(self._capacity):
            self.memory[i] = None
    

    # Standerd Array
    def std_append(self, value):
        assert self.size < self._capacity , "Full Array!"
        self.memory[self.size] = value
        self.size += 1
    
    # Expanding The Array Each Time
    def dynamic_append(self, value):
        # Create New Array O(N)
        expanded_array = (ctypes.py_object * (self.size + 1))()

        # Copy O(N)
        for i in range(self.size):
            expanded_array[i] = self.memory[i]

        # Replace
        del self.memory
        self.memory = expanded_array

        self.size += 1
        
    # Append With Capacity Trick
    def expand_capacity(self):
        # Create bigger one (x2) and copy 
        new_capacity = (self._capacity * 2)
        bigger_mem = (ctypes.py_object * new_capacity)()
        for i in range(self.size):
            bigger_mem[i] = self.memory[i]
        
        #  Intitalte reminder Pyobjects with Nones
        for r in range(i+1, new_capacity):
            bigger_mem[r] = None

        # Remove, replace the old one
        del self.memory
        self.memory = bigger_mem
        self._capacity = new_capacity


    def append(self, value):
        if self.size < self._capacity:
            self.memory[self.size] = value

        else: # Full Array (Capacity Trick)
            
            print(f"OOPS..! Full Memory , let's Expand")
            print(f"Capacity Before {self._capacity}")
            self.expand_capacity()
            self.memory[self.size] = value
            print(f"Capacity After {self._capacity}")
        
        self.size += 1
    

    def insert(self, index, value):
        if self.size >= self._capacity: # Array is Full
            self.expand_capacity()
        

        # Frist let's copy from end to index
        for i in range(self.size, index, -1):
            self.memory[i] = self.memory[i-1]
        
        # Insert our element
        self.memory[index] = value
        self.size += 1
            



        
    def __len__(self):
        return self.size
    
    def __getitem__(self, idx):
        try:
            return self.memory[idx]

        except IndexError:
            raise Exception("Check Your Index")
        
    
    def __setitem__(self, idx, value):
        try:
            self.memory[idx] = value
        
        except IndexError:
            raise Exception("Check Your Index")


    def __repr__(self):
        result = ''
        for i in range(self.size):
            result += str(self.memory[i]) + ', '
        return result
    
array = Array(8)
for i in range(20):
    array.append(i)

print(array)
print(array.size)
array.insert(array.size, 324)
print(array)