class Solution(object):
    def Duplicate(self,arr):
        empty = set()
        for i in arr:
            if i in empty:
                return True
            empty.add(i)
        return False
        
            
        