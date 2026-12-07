class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        
        

        prefix = [1] * len(nums)
        postfix = [1] * len(nums)

        # compute a prefix product array in O(n)
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        # compute a postfix product array in O(n)
        for i in range(len(nums) - 2, -1, -1):
            postfix[i] = postfix[i + 1] * nums[i + 1]


        # for each index, multiply prefix[i] by postfix[i]
        productExceptSelf = []
        for i in range(len(prefix)):
            productExceptSelf.append(prefix[i] * postfix[i])

        return productExceptSelf