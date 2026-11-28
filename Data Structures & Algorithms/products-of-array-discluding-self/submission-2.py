class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        overAllProduct = 0;
        zeroTracker = {};
        for i in range(len(nums)):
            if(nums[i] != 0):
                if(overAllProduct == 0):
                    overAllProduct = 1;
                overAllProduct *= nums[i];
            else:
                zeroTracker[i] = 0;

        ans = [];
        for j in range(len(nums)):
            if(nums[j] != 0):
                if(len(zeroTracker.keys()) == 0):
                    ans.append(overAllProduct//nums[j]);
                else:
                    ans.append(0);
            else:
                anyOtherZero = False;
                for k in zeroTracker.keys():
                    if(k != j):
                        anyOtherZero = True;
                if(anyOtherZero):
                    ans.append(0);
                else:
                    ans.append(overAllProduct);

        return ans;