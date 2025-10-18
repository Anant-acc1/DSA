class removed:
    pass

class HashTable:
    def __init__(self):
        self.capacity = 26
        self.table = [None] * self.capacity
        self.size = 0
    
    def H(self, char):
        """
        Hash index converter for single character
        Args: char: A variable of any data type
        Returns: Index of that variable in the table
        """
        return ord(str(char).lower()) - ord('a')

    def insert(self, word):
        """
        Insert word into hash table
        Args: word: A variable of any data type
        Returns: Insert the word per character in the table
        """
        word = str(word)
        for i in word:
            index = self.H(i)
            if self.table[index] is None:
                self.table[index] = 1
            else:
                self.table[index] += 1
            self.size += 1
        return

def is_anagram(word1, word2):
    word1 = str(word1)
    word2 = str(word2)
    T1 = HashTable()
    T2 = HashTable()
    T1.insert(word1)
    T2.insert(word2)
    if T1.size == T2.size:
        return T1.table == T2.table
    else:
        return False

print(is_anagram('car', 'tar'))