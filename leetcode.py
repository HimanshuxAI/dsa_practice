#198
def house_robber(nums):
    rob=0
    skip=0

    for num in nums:
        loot=max(rob,skip+num)
        skip=rob
        rob=loot

    return rob


print(house_robber([2,1,1,2]))



