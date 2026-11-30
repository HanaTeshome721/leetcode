class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        num=[]
      
        for t in tokens:
            if t not in "-+*/":
                num.append(int(t))
            else:
               n1=num.pop()
               n2=num.pop()
               if t=="-":
                  num.append(n2- n1)
               elif t=="+":
                 num.append(n1+ n2)
               elif t=="/":
                 num.append(int(n2/ n1))
               elif t=="*": 
                 num.append(n2* n1) 
            
        return num[0]       