class Solution:
    def secondHighest(self, s: str) -> int:
        digits = []

        for ch in s:
            if ch.isdigit():
                num = int(ch)

                if num not in digits:
                    digits.append(num)

        digits.sort(reverse=True)

        if len(digits) < 2:
            return -1

        return digits[1]