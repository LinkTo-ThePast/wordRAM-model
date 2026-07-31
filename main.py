import ctypes

class WordRAMSim:
    """
    MODEL OF COMPUTATION:
    This represents the physical universe.
    An array of w-bit words.
    In this case, w = 64. 
    """
    def __init__(self, size_in_words: int):
        # allocating raw contiguous C-style memory of 64 bits unsigned integers
        self._raw_memory = (ctypes.c_uint64 * size_in_words)()
        
    def hardware_get(self, address: int) -> int:
        """Axiom: accesing any arbitrary index is O(1)"""
        return self._raw_memory[address]
    
    def hardware_set(self, address: int, new_value: int):
        """Setting any value at arbitrary index is O(1)"""
        self._raw_memory[address] = new_value & 0xFFFFFFFFFFFFFFFF
        

class StaticArray:
    """ 
    -- DATA STRUCTURE --
    Solves the problem of the "static sequence" interface using the word RAM model. 
    
    """
    def __init__(self, base_address: int, capacity: int, ram: WordRAMSim):
        self.ram = ram
        self.base_address = base_address
        self.capacity = capacity
    
    def get_at(self, index_i: int) -> int:
        """implementation of the interface operation _get_at(i)"""
        if index_i < 0 or index_i >= self.capacity:
            raise IndexError("Sequence out of bounds!")
        
        target_address = self.base_address + index_i
        return self.ram.hardware_get(target_address)
    
    def set_at(self, index_i: int, new_value: int):
        if index_i < 0  or index_i >= self.capacity:
            raise IndexError("Sequence out of bounds!")
        
        target_address = self.base_address + index_i
        self.ram.hardware_set(target_address, new_value)


machine_ram = WordRAMSim(1024)


my_array = StaticArray(base_address=500, capacity=5, ram=machine_ram)

my_array.set_at(2, 9999)
print(my_array.get_at(2))
    