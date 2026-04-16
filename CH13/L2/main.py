def find_min(nums):
    my_smaller_number = float("inf")
    for n in nums:
        if n < my_smaller_number:
            my_smaller_number = n
    return my_smaller_number
