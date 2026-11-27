class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        
        maxRight = -1 
        for i in range (len(arr) -1, -1, -1):
            newMax = max(maxRight, arr[i])
            arr[i] = maxRight
            maxRight = newMax

        return arr
            
            

            
            
