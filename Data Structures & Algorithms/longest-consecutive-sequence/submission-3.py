class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #nums = [4,5,6]
        numset = set(nums)
        max_len = 0

        for each_number in nums:
            #print("***each number***",each_number)
            if each_number -1 not in numset:
                current_number = each_number
                current_length = 1
                #print("***current_number 1***",current_number)
                #print("***current_length 1***",current_length)

                while current_number+1 in numset:
                   # print("*** while loop1 =",current_number)
                    current_length+=1
                    current_number+=1
                    #print("*** while loop2 current_number =",current_number)
                    #print("*** while loop2 current_length =",current_length)

                max_len = max(current_length,max_len)
                #print("**max_len***",max_len)
        return max_len
            

