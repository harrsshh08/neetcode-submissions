import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        ans = tokens[0]
        ops = {"+": operator.add,
               "-": operator.sub,
               "*": operator.mul,
               "/": lambda x, y: int(x / y)}
        s = ""
        for i in range(len(tokens)):
            if tokens[i] in ops:
                a = res.pop()
                b = res.pop()
                ans = ops[tokens[i]](b,a)
                
                res.append(ans)
            else:
                res.append(int(tokens[i]))
        print(res)
        return int(ans)