class Solution:
    def isPalindrome(self, s: str) -> bool:


        clean = []
        for ch in s:
            if ch.isalnum():
                clean.append(ch.lower())

        ls = 0
        rs = len(clean) -1
        while ls <= rs:
            if clean[ls] != clean[rs]:
                return False
            ls += 1
            rs -= 1
        return True