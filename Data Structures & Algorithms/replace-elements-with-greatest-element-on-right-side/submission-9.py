class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        
        replace = -1

        for i in range(len(arr)-1, -1, -1):
            if arr[i] > replace:
                replace, arr[i] = arr[i], replace
            else:
                arr[i] = replace

        return arr