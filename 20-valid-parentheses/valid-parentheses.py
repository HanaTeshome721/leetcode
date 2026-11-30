class Solution:
    def isValid(self, s: str) -> bool:
        close={ ")": "(",
                "]":"[",
                "}":"{"
                }
        st=[]
        for c in s:
            if c not in close:
                st.append(c)
            else:
                if not st or close[c]!=st[-1]:
                    return False
                else:
                    st.pop()
        return not st               
