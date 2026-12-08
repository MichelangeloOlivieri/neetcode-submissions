class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_word = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        trie = Trie()
        for w in words:
            trie.insert(w)

        m = len(board)
        n = len(board[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        res = []

        def dfs(r, c, word, curr):
            if (r < 0 or r > m - 1 or
                c < 0 or c > n - 1 or 
                board[r][c] == "#" or
                board[r][c] not in curr.children):
                    return
                
            letter = board[r][c]
            board[r][c] = "#"
            word.append(letter)
            following = curr.children[letter]

            if following.is_word:
                res.append("".join(word))
                following.is_word = False

            for dr, dc in directions:
                new_r, new_c = r + dr, c + dc
                dfs(new_r, new_c, word, following)

            board[r][c] = letter
            word.pop()

        for i in range(m):
            for j in range(n):
                dfs(i, j, [], trie.root)

        return res

"""
- Time complexity: O(M * N * 3**L), where M = len(grid), N = len(grid[0]) and L = max({len(s) | s in words}).
- Space complexity: O(P * L), where P = len(words). 
"""