class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        cur=''
        for c in path + "/":
            if c=="/":
                if cur=="..":
                    if stack:
                       stack.pop() 

                elif cur!="" and cur!=".":
                    stack.append(cur)
                cur=""
            else:
                cur+=c
        return "/" + "/".join(stack) 


        stack = []
        s = path.split('/')

        for part in s:
            if part == "" or part == ".":
                continue
            elif part == "..":
                if stack != []:
                    stack.pop()
            else:
                stack.append(part)

        return "/" + "/".join(stack)               