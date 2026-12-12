Given 2 numbers N and K followed by N elements,print the number of repetition of K otherwise print '-1' if the element not found.

Input Format

first input consists of array size
second input consists of target value
third input consists of array elements
Constraints

No Constraints

Output Format

Execute the output of given format

Sample Input 0

6 2
1 2 3 5 8 7
Sample Output 0

0
Sample Input 1

6 2
1 2 3 2 8 7
Sample Output 1

1
Sample Input 2

7 3
1 3 3 2 8 7 3
Sample Output 2

2
Sample Input 3

7 3
1 3 3 2 8 7 3
Sample Output 3

2
Sample Input 4

8 2
1 2 3 2 8 2 3 2
Sample Output 4

3


n, k = map(int, input().split())
arr = list(map(int, input().split()))
c = 0
for i in arr:
  if k ==i:
    c += 1
if c == 0:
  print(-1)
else:
  print(c-1)


