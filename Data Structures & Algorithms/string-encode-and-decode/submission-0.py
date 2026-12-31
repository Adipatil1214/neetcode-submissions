class Solution:
    displace = 5
    def encode(self, strs: List[str]) -> str:

        encoded_words = ""

        for word in strs:
            for ch in word:
                code = ord(ch)
                encoded_words =encoded_words + str(code) 
                encoded_words = encoded_words + "#"
            encoded_words = encoded_words + "$"
        print(encoded_words)
        return encoded_words
        


    def decode(self, s: str) -> List[str]:
            decoded_words = []
            current_word = ""

            while len(s) > 0:
                if s[0] == "$":
                
                    decoded_words.append(current_word)
                    current_word = ""
                    s = s[1:]
                else:
                
                    hash_pos = s.index("#")
                    code_text = s[:hash_pos]
                    letter = chr(int(code_text))
                    current_word = current_word + letter

                
                    s = s[hash_pos + 1 :]

            return decoded_words
