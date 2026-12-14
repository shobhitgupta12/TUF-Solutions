class Solution:
    def GCD(self, n1, n2):
        largest = 1

        for i in range(min(n1, n2), 0,-1):
            if (n1 % i == 0 and n2 % i == 0):
                return i