class Solution:
    def calPoints(self, operations) -> int:
        a = []
        for i in range(0,len(operations)):
            print(f"current index : {i}")
            print(f"idx:{i}, a : {a} , operations[i]: {operations[i]} ")
            if operations[i] == '+':
                val = sum(a[-2:])
                a.append(val)
            elif operations[i] == 'D':
                print(f'val a[-1]: {a[-1]}')
                val = 2 * (a[-1])
                a.append(val)
                print(f'array after D: {a}')
            elif operations[i] == 'C':
                a.pop()
            else:
                a.append(int(operations[i]))
            print(f"end of idx: {i}, array: {a}")
        
        return sum(a)