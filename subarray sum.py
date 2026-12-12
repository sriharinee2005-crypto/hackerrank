Given a sequence of integers, referred to as ‘nums’, and another integer ‘k’, the task is to find the total count of subarrays where the sum equals ‘k’. A subarray is defined as a continuous, non-empty sequence of elements within the array.

Example 1:

Input: nums = [1,1,1], k = 2

Output: 2

Example 2:

Input: nums = [1,2,3], k = 3

Output: 2

Input Format

Input corresponds to the array elements and the target values.
Constraints

The length of ‘nums’ is between 1 and 2 * 10^4 inclusive.
Each element in ‘nums’ is between -1000 and 1000 inclusive.
‘k’ is between 10^7 and 10^7 inclusive.
Output Format

Execute the total count of subarray whereas equals to the target values.

Sample Input 0

4
4 3 2 1
7
Sample Output 0




nums = []
while True:
    try:
        line = input().split()
        for x in line:
            nums.append(int(x))
    except EOFError:
        break

n = nums[0]
arr = nums[1:n+1]
k = nums[n+1]

count = 0
total = 0
seen = {0: 1}

for x in arr:
    total += x
    if (total - k) in seen:
        count += seen[total - k]
    if total in seen:
        seen[total] += 1
    else:
        seen[total] = 1

print("The count of the subarray whereas equals to the target is :", count)


The count of the subarray whereas equals to the target is : 1
