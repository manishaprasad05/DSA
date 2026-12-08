#selection sort

salary=[50000,25000,60000,30000,45000]
n=len(salary)
for i in range(n):
    min_index=i
    for j in range (i+1,n):
        if salary[j]<salary[min_index]:
            min_index=j
    salary[i],salary[min_index]=salary[min_index],salary[i]
            
print("sorted selection sort:",salary)
            
