Write a program to find the type of array as whether it is even, odd or mixed. If all the elements of an array are even, then display the array type as even. If all the elements of an array are odd, then display the array type as odd. If an array has both even and odd elements, then display the array type as mixed.

Input Format

Input consists of 1 integer and 1 array.
Integer corresponds to the size of the array.
Constraints

No Constraints

Output Format

print the statement whether the given array type is even, odd or mixed
Sample Input 0

5
9
2
1
3
5
Sample Output 0

Mixed
Sample Input 1

4
2
4
6
8
Sample Output 1

Even
Sample Input 2

3
1
3
5
Sample Output
Odd






n = int(input())

even_count = 0
odd_count = 0

for _ in range(n):
    x = int(input())
    if x % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

if even_count == n:
    print("Even")
elif odd_count == n:
    print("Odd")
else:
    print("Mixed")


Odd
