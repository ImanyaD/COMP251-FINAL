class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.is_end_of_word = True

    def search_prefix(self, prefix):
        current = self.root

        for char in prefix:
            if char not in current.children:
                return []

            current = current.children[char]

        words = []
        self.collect_words(current, prefix, words)
        return words

    def collect_words(self, node, prefix, words):
        if node.is_end_of_word:
            words.append(prefix)

        for char in node.children:
            self.collect_words(node.children[char], prefix + char, words)