class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = [];
        sortedNums = sorted(nums);
        for i in range(len(sortedNums)-1):
            num1 = sortedNums[i];
            num2Index = i+1;
            num2 = sortedNums[num2Index];
            num3Index = len(sortedNums)-1;
            num3 = sortedNums[num3Index];

            while(num2Index != num3Index):
                if(num1 + num2 + num3 == 0 and [num1,num2,num3] not in result):
                    result.append([num1, num2, num3]);
                    num2Index += 1;
                    num2 = sortedNums[num2Index];
                elif(num1 + num2 + num3 > 0):
                    num3Index -= 1;
                    num3 = sortedNums[num3Index];
                else:
                    num2Index += 1;
                    num2 = sortedNums[num2Index];
            
        return result;
