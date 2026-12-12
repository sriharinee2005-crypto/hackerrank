Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.

A shift on s consists of moving the leftmost character of s to the rightmost position.

For example, if s = "abcde", then it will be "bcdea" after one shift

Input Format

Example 1:

Input: s = "abcde", goal = "cdeab" Output: true

Example 2:

Input: s = "abcde", goal = "abced" Output: false

Constraints

1 <= s.length, goal.length <= 100 s and goal consist of lowercase English letters.

Output Format

Execute the Boolean statement.

Sample Input 0

abcde
cdeab
Sample Output 0

true
Sample Input 1

abcde
cedba
Sample Output 1




s = list(input().strip())
goal = list(input().strip())
out = False

for i in range(len(s)):
    if s == goal:
        out = True
        break
    temp = s[0]
    for j in range(1, len(s)):
        s[j - 1] = s[j]
    s[len(s) - 1] = temp

if out:
    print("true")
else:
    print("false")


false
