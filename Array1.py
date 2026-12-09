import ctypes
class Array:
    def __init__(self,size):
        assert size>0
        self._size=size
        pyArrayType=ctypes.py_object*size
        self._elements=pyArrayType()
        self.clear(None)
        
    def __len__(self):
        return self._size
    
    def __getitem__(self, index):
        assert index >= 0 and index < len(self), "array subscript out of range" 
        return self._elements[index]
    
    def __setitem__(self,index,value):
        assert index >= 0 and index < len(self), "array subscript out of range"
        self._elements[index] = value
        
    def clear(self,value):
        for i in range(len(self)) :
            self._elements[i] = value
                
if __name__ == "__main__":
    salary = Array(5)
    for i in range(5):
        salary[i] = 1000 * (i+25)
        
        for i in range(5):
            print(salary[i])
        
                   