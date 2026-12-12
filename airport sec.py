Airport security officials have confiscated several item of the passengers at the security check point. All the items have been dumped into a huge box (array). Each item possesses a certain amount of risk[0,1,2]. Here, the risk severity of the items represent an array[] of N number of integer values. The task here is to sort the items based on their levels of risk in the array. The risk values range from 0 to 2.

Example :1

Input :

7 -> Value of N

[1,0,2,0,1,0,2]-> Element of arr[0] to arr[N-1], while input each element is separated by new line.

Output :

0 0 0 1 1 2 2 -> Element after sorting based on risk severity

Example 2:

input : 10 -> Value of N

[2,1,0,2,1,0,0,1,2,0] -> Element of arr[0] to arr[N-1], while input each element is separated by a new line.

Output :

0 0 0 0 1 1 1 2 2 2 ->Elements after sorting based on risk severity.

Explanation: In the above example, the input is an array of size N consisting of only 0’s, 1’s and 2s. The output is a sorted array from 0 to 2 based on risk severity.

Input Format

Array size and array elements

Constraints

No Constraints

Output Format

Execute the given format output

Sample Input 0

6
2 2 0 0 2 1
Sample Output 0



nums = []
while True:
    try:
        s = input() + " "
        temp = ""
        for ch in s:
            if ch != " " and ch != "\t" and ch != "\r":
                temp += ch
            elif temp != "":
                nums += [int(temp)]
                temp = ""
    except EOFError:
        break

n = nums[0]
c0 = 0
c1 = 0
c2 = 0

# Count 0s, 1s, and 2s
for i in range(1, n + 1):
    if nums[i] == 0:
        c0 += 1
    elif nums[i] == 1:
        c1 += 1
    else:
        c2 += 1


0 0 1 2 2 2
