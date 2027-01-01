class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        n = len(word)
        vowelMap = {'a': 0, 'e': 1, 'i': 2, 'o': 3, 'u': 4}

        nextConsonant = [n] * n
        nextIdx = n
        for i in range(n - 1, -1, -1):
            nextConsonant[i] = nextIdx
            if word[i] not in vowelMap:
                nextIdx = i

        vowels = [0] * 5
        uniqueVowels = 0
        consonants = 0
        l = 0
        res = 0

        for r in range(n):
            v = vowelMap.get(word[r], -1)
            if v != -1:
                if vowels[v] == 0:
                    uniqueVowels += 1
                vowels[v] += 1
            else:
                consonants += 1

            while consonants > k:
                lv = vowelMap.get(word[l], -1)
                if lv != -1:
                    vowels[lv] -= 1
                    if vowels[lv] == 0:
                        uniqueVowels -= 1
                else:
                    consonants -= 1
                l += 1

            while uniqueVowels == 5 and consonants == k:
                res += nextConsonant[r] - r
                lv = vowelMap.get(word[l], -1)
                if lv != -1:
                    vowels[lv] -= 1
                    if vowels[lv] == 0:
                        uniqueVowels -= 1
                else:
                    consonants -= 1
                l += 1

        return res