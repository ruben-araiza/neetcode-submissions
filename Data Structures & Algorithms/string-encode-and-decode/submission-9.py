class Solution:

    def encode(self, strs: List[str]) -> str:
        size = str(len(strs))
        lengths = ""
        for s in strs:
            l = len(s)
            lengths += f"{l}/"
        
        header = f"{size}/{lengths}"
        body = "".join(strs)
        outbound = f"{header}{body}"
        return outbound



    def decode(self, s: str) -> List[str]:
        first_split = s.index("/")

        size, blob = s[:first_split], s[first_split + 1:]
        lengths = []
        for _ in range(int(size)):
            split_index = blob.index("/")
            l, blob = blob[:split_index], blob[split_index + 1:]
            lengths.append(int(l))

        start = 0
        result = list()
        for l in lengths:
            result.append(blob[start: start + l])
            start += l
        return result
