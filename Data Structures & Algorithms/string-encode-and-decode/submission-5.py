class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for _str in strs:
            n = len(_str)
            encoded_str = str(n) + '#' + _str
            encoded += encoded_str
        return encoded

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        length_str = ''
        while i < len(s):
            if s[i] == '#':
                length = int(length_str)
                str_start_id = i+1
                str_end_id = i+1+length

                strs.append(s[str_start_id: str_end_id])
                length_str = ''
                i = str_end_id
            else:
                length_str += s[i]
                i += 1
        return strs

            