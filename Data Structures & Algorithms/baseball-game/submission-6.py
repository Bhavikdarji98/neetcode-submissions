class Solution:
    def calPoints(self, operations: List[str]) -> int:
        result =[]
        n = len(operations)
        for i in range(n):                
            if operations[i]=="+":
                _sum = result[-1]+result[-2]
                result.append(_sum)
            elif operations[i]=="C":
                result.pop()
            elif operations[i]=="D":
                last_num = result[-1]
                result.append(last_num*2)
            else:
                result.append(int(operations[i]))
        
        return sum(result)

