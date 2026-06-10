class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        rezultat = []
        nums.sort()

        for i in range(len(nums)):
            if nums[i]>0:
                break
            
            if i>0 and nums[i] == nums[i-1]:
                continue
            
            levi = i+1
            desni = len(nums) - 1
            
            while levi < desni:
                trenutni_zbir = nums[i] + nums[levi] + nums[desni]

                if trenutni_zbir == 0:
                    rezultat.append([nums[i], nums[levi], nums[desni]])

                    levi += 1
                    desni -= 1

                    while levi < desni and nums[levi] == nums[levi -1]:
                        levi +=1
                    while levi < desni and nums[desni] == nums[desni+1]:
                        desni -=1
                
                elif trenutni_zbir < 0:
                    levi += 1
                else:
                    desni -=1
                    
        return rezultat
