nums = [20,2,2,20,32,122,31,1232,1221,1221,123,145]
store_value = 0
conuter = 0
for b in nums:
    if conuter==0:
      conuter+=1
      store_value+=b
    else:
        if store_value == b:
            print("this is a dublicate value")
            break
        else:
            max_number = max(nums)
            nums.remove(max_number)
            second_max = max(nums)
            print("second largest item is: ", second_max)
            break
# output:
# 1221
