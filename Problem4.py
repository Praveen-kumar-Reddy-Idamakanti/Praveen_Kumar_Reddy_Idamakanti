# we will be given  a list
# we must return how many numbers are multiplies of didgit from 1 to 9


nums=  [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30, 7]
dic={}

for i in range(1,10):
    cnt=0
    for num in nums:
        if num%i==0:
            cnt+=1
    dic[i]=cnt
print(dic)