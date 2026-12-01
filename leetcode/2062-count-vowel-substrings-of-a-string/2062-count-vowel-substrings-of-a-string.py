class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        v = ['a', 'e', 'i', 'o', 'u']
        c = 0
        i = 0
        while i < (len(word)):
            if word[i] in v:
                j = i
                while j < len(word) and word[j] in v:
                    j += 1
                if len(set(word[i:j])) >= 5:
                    for start in range(i, j):
                        seen = set()
                        for end in range(start, j):
                            seen.add(word[end])
                            if len(seen) == 5:
                                c += 1
                    i = j
                else:
                    i += 1
            else:
                i += 1
        return c