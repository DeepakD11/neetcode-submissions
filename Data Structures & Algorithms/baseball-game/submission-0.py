class Solution:
    def calPoints(self, operations: list[str]) -> int:
        sum =0
        rec =[]
        for op in operations:
            if op.lstrip('-').isdigit():
                rec.append(op)
                sum += int(op)
            elif op == 'C' :
                a = rec.pop()
                sum -= int(a)
            elif op == 'D':
                a =int(rec[-1])*2
                rec.append(a)
                sum += int(a)
            else:
                a = int(rec[-1]) + int(rec[-2])
                rec.append(a)
                sum += int(a)


        return sum
        