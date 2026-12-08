#bubble sort: (>)=ascending,(<)=descending

salary=[50000,25000,60000,30000,45000]
n=len(salary)
for i in range(n):
    for j in range (0,n-i-1):
        if salary[j]>salary[j+1]:
            salary[j],salary[j+1]=salary[j+1],salary[j]
print("sorted bubble sort:",salary)
            
