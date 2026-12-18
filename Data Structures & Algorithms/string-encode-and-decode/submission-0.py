class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_result = []
        for s in strs:
            encoded_result.append(str(len(s)) + "#" + s)
        return "".join(encoded_result)

    def decode(self, s: str) -> List[str]:
        decoded_strs, i = [], 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i : j])
            word = s[j+1 : j + length + 1]
            decoded_strs.append(word)
            i = j + length + 1
        return decoded_strs


