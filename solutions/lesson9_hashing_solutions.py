# Lesson 9 Solutions: Hashing

def character_count(s):
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    return counts


def first_non_repeating(s):
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    for char in s:
        if counts[char] == 1:
            return char
    return None


def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


if __name__ == "__main__":
    # Test assertions
    print("Testing character_count...")
    assert character_count("google") == {'g': 2, 'o': 2, 'l': 1, 'e': 1}
    assert character_count("") == {}
    print("character_count passed!")

    print("\nTesting first_non_repeating...")
    assert first_non_repeating("leetcode") == "l"
    assert first_non_repeating("loveleetcode") == "v"
    assert first_non_repeating("aabb") is None
    print("first_non_repeating passed!")

    print("\nTesting two_sum...")
    assert two_sum([2, 7, 11, 15], 9) in [[0, 1], [1, 0]]
    assert two_sum([3, 2, 4], 6) in [[1, 2], [2, 1]]
    assert two_sum([3, 3], 6) in [[0, 1], [1, 0]]
    print("two_sum passed!")
    
    print("\nAll tests passed successfully!")
