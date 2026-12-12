Given an array arr[], the task is to find the count of array elements whose perfect square are already present in the array. and find the sum of all the perfect square elements present in the array.

Input Format

First input Corresponds to the array size. Second input Corresponds to the array elements.

Constraints

No Constraints

Output Format

Find the count of perfect square and sum of the perfect square values.

Sample Input 0

6
1 2 3 4 5 9
Sample Output 0

The Perfect Square Values are 1 4 9
The Number of Perfect Squares are 3
The Sum of Perfect Square is 14
Sample Input 1

3
2 36 49
Sample Output 1

The Perfect Square Values are 36 49
The Number of Perfect Squares are 2
The Sum of Perfect Square is 85






n=int(input())
arr=list(map(int,input().split()))
count=0
sum1=0
sq=[]
for a in arr:
    for i in range(a+1):
        if i*i==a:
            sq.append(a)
            count+=1
            sum1+=a
            break
print("The Perfect Square Values are",*sq)
print("The Number of Perfect Squares are", count)
print("The Sum of Perfect Square is",sum1)
