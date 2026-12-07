class Solution:

    def encode(self, strs: List[str]) -> str:
        # Encode each string into one string by using
        # its length, a delimiter (#), and then the string itself
        encoded_string = []
        for s in strs:
            encoded_string.append(str(len(s)))
            encoded_string.append("#")
            encoded_string.append(s)
        
        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:
        # Use the information we have in our encoded string (the 
        # length and delimiter of each string) to decode the strings
        decoded_strs = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            decoded_strs.append(s[j+1:j+1+length])
            i = j + 1 + length
        
        return decoded_strs