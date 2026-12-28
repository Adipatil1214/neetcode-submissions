class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        slet = []
        tlet = []
        for let in s:
            slet.append(let)
        for let in t:
            if (let not in slet):
                return False
            slet.remove(let)
            tlet.append(let)
        if(len(slet) != 0):
            return False
        return True