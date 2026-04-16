def remove_nonints(nums):
    just_int = []
    for algo in nums:
        if type(algo) == int:
            just_int.append(algo)
    return just_int