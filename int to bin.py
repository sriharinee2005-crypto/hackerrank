oseph is learning digital logic subject which will be for his next semester. He usually tries to solve unit assignment problems before the lecture. Today he got one tricky question. The problem statement is “A positive integer has been given as an input. Convert decimal value to binary representation. Toggle all bits of it after the most significant bit including the most significant bit. Print the positive integer value after toggling all bits”.

Explanation:

Binary representation of 10 is 1010. After toggling the bits(1010), will get 0101 which represents “5”. Hence output will print “5”.
Input Format

Input :

10 -> Integer

Constraints

No Constraints

Output Format

Output :

5 -> result- Integer

Sample Input 0

10
Sample Output 0

5





n = int(input())
place = 1
ans = 0

while n != 0:
  rem = n % 2
  n = n // 2
  flipped = 1 - rem
  ans = ans + (place * flipped)
  place = place * 2

print(ans)

