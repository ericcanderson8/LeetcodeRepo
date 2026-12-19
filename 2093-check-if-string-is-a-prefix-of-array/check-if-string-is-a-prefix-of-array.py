class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        endings = set()
        current = 0
        for word in words:
            endings.add(current + len(word))
            current += len(word)

        if len(s) in endings and "".join(words)[:len(s)] == s:
            return True
        else:
            return False

        