class removed:
    pass

class HashTable:
    def __init__(self):
        self.capacity = 26
        self.table = [0] * self.capacity
        self.size = 0

    @staticmethod
    def H(char):
        """
        Hash index converter for single character
        Args: char: A variable of any data type
        Returns: Index of that variable in the table
        """
        return int(ord(str(char).lower()) - ord('a'))

    def insert(self, word):
        """
        Insert a word into hash table
        Args: word: A variable of any data type
        Returns: Insert the word per character in the table
        """
        word = str(word)
        for i in word:
            index = self.H(i)
            self.table[index] += 1
            self.size += 1
        return

l = ["eat", "tea", "tan", "ate", "nat", "bat", "tab"]

def group_anagrams(words):
    out = []
    tables = []

    for word in words:
        new_hash_table = HashTable()
        new_hash_table.insert(word)
        tables.append((new_hash_table.table, word))

    while tables:
        current_table, current_word = tables.pop(0)
        group = [current_word]

        i = 0
        while i < len(tables):
            if tables[i][0] == current_table:
                group.append(tables[i][1])
                tables.pop(i)
            else:
                i += 1

        out.append(group)

    return out

print(group_anagrams(l))