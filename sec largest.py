Write the program to find the second-largest element in the array.

Input Format

Input consists of 1 integer and 1 array. Integer corresponds to the size of the array.

Constraints

No Constraints

Output Format

Find the second largest number

Sample Input 0

3
1
3
2
Sample Output 0

The Second Largest Number is 2
Sample Input 1

4
11
44
22
55
Sample Output 1

The Second Largest Number is 44





n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
maxn=None
secm=None
for i in arr:
    if maxn==None or i>maxn:
        secm=maxn
        maxn=i
    elif i!=maxn and (secm is None or i>secm):
        secm = i
print("The Second Largest Number is",secm)







