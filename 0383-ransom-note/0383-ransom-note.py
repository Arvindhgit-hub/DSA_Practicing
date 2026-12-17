class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count_r = Counter(ransomNote)
        count_m = Counter(magazine)
        for i in count_r:
            if count_r[i] > count_m[i]:
                return False
        return True        