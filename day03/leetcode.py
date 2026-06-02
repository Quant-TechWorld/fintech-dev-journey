# def is_palindrome(s: str) -> bool:
#         cleaned = []
#         for i in s:
#             if i.isalnum():
#                 cleaned.append(i.lower())
#         text = "".join(cleaned)
#         return text == text[::-1]
# print(is_palindrome("A man, a plan, a canal: Panama"))    
# 
# def twoSum(numbers, target):
#         seen = {}
#         for i,num in enumerate(numbers): 
#             compliment = target - num
#             if compliment in seen:
#                 return [seen[compliment] +1,i +1]
#             seen[num] = i
#         return []
# twoSum([2,7,11,15],9)   
# 
class Solution(object):

    def threeSum(self, nums):

        nums.sort()

        result = []

        for i in range(len(nums)):

            # Skip duplicate fixed numbers
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if total < 0:
                    left += 1

                elif total > 0:
                    right -= 1

                else:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate right values
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return result

