def selection(nums):
    min_profit = nums[0]
    max_profit = 0

    for i in nums:
        min_profit = min(min_profit,i)
        profit = i - min_profit
        max_profit = max(max_profit,profit)
    return max_profit

print(selection([7,1,5,3,6,4]))
