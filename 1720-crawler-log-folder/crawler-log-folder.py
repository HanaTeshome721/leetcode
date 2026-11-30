class Solution:
    def minOperations(self, logs: list[str]) -> int:
        st=[]
        for c in logs:
            if c=="./":
                continue
            elif  st and c=="../":
                st.pop()
            else:
                if c=="../":
                    continue
                st.append(c)
        return len(st)                