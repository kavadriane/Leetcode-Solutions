class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        distinct = []

        for word in arr:
            if arr.count(word) == 1:
                distinct.append(word)

        if len(distinct) < k:
            return ""

        return distinct[k - 1]