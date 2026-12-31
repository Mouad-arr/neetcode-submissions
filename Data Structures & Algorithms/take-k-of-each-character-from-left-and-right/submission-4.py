class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        n = len(s)

        total_a = s.count('a')
        total_b = s.count('b')
        total_c = s.count('c')

        if total_a < k or total_b < k or total_c < k:
            return -1

        i = j = 0
        a = b = c = 0
        mx = 0

        while i < n:
            if s[i] == 'a':
                a += 1
            elif s[i] == 'b':
                b += 1
            else:
                c += 1

            while a > total_a-k or b > total_b-k or c > total_c-k:
                if s[j] == 'a':
                    a -= 1
                elif s[j] == 'b':
                    b -= 1
                else:
                    c -= 1
                j += 1

            mx = max(mx, i-j+1)
            i += 1

        return n-mx