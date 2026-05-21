# Lesson 9: Hashing Practice Problems

def character_count(s):
    """
    Counts characters in string 's' using a Python dictionary.
    
    Time Complexity: O(N)
    Space Complexity: O(U) where U is unique characters
    """
    # TODO: Implement your solution here
    pass


def first_non_repeating(s):
    """
    Finds the first non-repeating character in string 's' and returns it.
    If none exists, return None.
    
    Time Complexity: O(N)
    Space Complexity: O(U)
    """
    # TODO: Implement your solution here
    pass


def two_sum(nums, target):
    """
    Finds the two indices in 'nums' that sum up to 'target'.
    Solve this in O(N) time and O(N) space using a hash map (dictionary).
    Do not use the O(N^2) brute-force nested loops approach!
    
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions

    # 1. Character Count
    print("Testing character_count...")
    assert character_count("google") == {'g': 2, 'o': 2, 'l': 1, 'e': 1}
    assert character_count("") == {}
    print("character_count passed!")

    # 2. First Non-Repeating Character
    print("\nTesting first_non_repeating...")
    assert first_non_repeating("leetcode") == "l"
    assert first_non_repeating("loveleetcode") == "v"
    assert first_non_repeating("aabb") is None
    print("first_non_repeating passed!")

    # 3. Two Sum
    print("\nTesting two_sum...")
    assert two_sum([2, 7, 11, 15], 9) in [[0, 1], [1, 0]]
    assert two_sum([3, 2, 4], 6) in [[1, 2], [2, 1]]
    assert two_sum([3, 3], 6) in [[0, 1], [1, 0]]
    print("two_sum passed!")
    
    print("\nAll tests passed successfully!")
