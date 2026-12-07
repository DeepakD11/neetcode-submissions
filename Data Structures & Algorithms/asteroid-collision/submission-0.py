class Solution:
    def asteroidCollision(self, ast: list[int]) -> list[int]:
        st = []
        j=0 
        while j < len(ast):
            if len(st) ==0 or st[-1]*ast[j] >0:
                st.append(ast[j])
                j+=1
            else:
                if abs(st[-1]) < abs(ast[j]) and st[-1]>0:
                    st.pop()
                elif abs(st[-1]) == abs(ast[j]) and st[-1]>0:
                    st.pop()
                    j+=1
                else:
                    if st[-1]<0:
                        st.append(ast[j])
                    j+=1
        return st

        