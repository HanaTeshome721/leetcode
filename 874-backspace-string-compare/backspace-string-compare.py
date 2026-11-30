class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        sts=[]
        for ch in s:
            if ch!="#":
                sts.append(ch)
            else:
                if sts:
                   sts.pop()
        stt=[]    
        for ch in t:
            if ch!="#":
                stt.append(ch)
            else:
                if stt:
                  stt.pop()
              
        return "".join(sts)=="".join(stt)                