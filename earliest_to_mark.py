
def earliestSecondToMarkIndices(nums: list[int], CI: list[int]) -> int:
    m = len(CI)
    n = len(nums)
    
    CI = [x-1 for x in CI]

    
    for ans in range(1,m+1):
        print("ans", ans)
        last = [-1]*n
        print("last", last)
        
        for i in range(ans):
            last[CI[i]] = i
        
        print("last", last)

        if last[0] ==-1:continue 
            
        mark = 0
        cnt = 0 
        
        for s in range(ans):
            if s == last[CI[s]]: 
                if cnt>=nums[CI[s]]:
                    cnt-=nums[CI[s]]
                    mark+=1
                else: 
                    break
            else: 
                cnt+=1 
                
        
        if mark == n: 
            return ans
        

    return -1

if __name__ == "__main__":
    nums = [1,3]
    changeIndices = [1,1,1,2,1,1,1]
    print(earliestSecondToMarkIndices(nums, changeIndices))
