# Lesson 3: Strings Practice Problems
# Complete each function to solve common string manipulation tasks.

def count_vowels_consonants(s):
    """
    Counts the number of vowels and consonants in the string 's'.
    Ignore spaces, numbers, and special characters. Casing is case-insensitive.
    Returns a tuple: (vowel_count, consonant_count)
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    # TODO: Implement your solution here
    pass


def char_frequency(s):
    """
    Returns a dictionary with the frequency of each character in string 's'.
    Include all characters (spaces, punctuation, etc.).
    
    Time Complexity: O(N)
    Space Complexity: O(U) where U is unique characters
    """
    # TODO: Implement your solution here
    pass


def is_palindrome(s):
    """
    Checks if a string is a palindrome, ignoring non-alphanumeric characters and casing.
    Example: "A man, a plan, a canal: Panama" -> True
    
    Time Complexity: O(N)
    Space Complexity: O(1) -> Must do it in-place using two pointers!
    """
    # TODO: Implement your solution here
    pass


def are_anagrams(s1, s2):
    """
    Checks if s1 and s2 are anagrams of each other (contain exact same characters).
    Ignore spaces and casing.
    
    Time Complexity: O(N)
    Space Complexity: O(1) or O(N) depending on approach
    """
    # TODO: Implement your solution here
    pass


if __name__ == "__main__":
    # Test cases to verify your solutions
    
    # 1. Count Vowels & Consonants
    print("Testing count_vowels_consonants...")
    assert count_vowels_consonants("Hello World!") == (3, 7)
    assert count_vowels_consonants("123 Python!!!") == (1, 5)
    assert count_vowels_consonants("") == (0, 0)
    print("count_vowels_consonants passed!")

    # 2. Character Frequency
    print("\nTesting char_frequency...")
    assert char_frequency("aba") == {'a': 2, 'b': 1}
    assert char_frequency("") == {}
    print("char_frequency passed!")

    # 3. Palindrome Check
    print("\nTesting is_palindrome...")
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome(" ") is True
    print("is_palindrome passed!")

    # 4. Anagram Check
    print("\nTesting are_anagrams...")
    assert are_anagrams("Listen", "Silent") is True
    assert are_anagrams("cat", "rat") is False
    assert are_anagrams("public relations", "crap built on lies") is True
    print("are_anagrams passed!")
    
    print("\nAll tests passed successfully!")
