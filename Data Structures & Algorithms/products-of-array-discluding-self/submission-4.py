class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        overall = 1;
        hadZero = False;
        hadMultipleZero = False;
        for num in nums:
            if(num != 0):
                overall *= num;
            else:
                if(hadZero):
                    hadMultipleZero = True;
                hadZero = True;
        if(hadMultipleZero):
            result = [0 for num in nums];
        elif(hadZero):
            result = [int(overall) if num ==  0 else 0 for num in nums];
        else:
            result = [int(overall/num) for num in nums];
        return result;