#Merge sort

def merge(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=merge(arr[:mid])
    right=merge(arr[mid:])
    result=[]

    while left and right:
        if left[0]<=right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    return result+left+right

arr=[30,23,4,48]
print(merge(arr))
    
    
    
