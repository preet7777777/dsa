# Lesson 3 Solutions: Strings

def count_vowels_consonants(s):
    vowels = set("aeiouAEIOU")
    vowel_count = 0
    consonant_count = 0
    for char in s:
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    return (vowel_count, consonant_count)


def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq


def is_palindrome(s):
    left = 0
    right = len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


def are_anagrams(s1, s2):
    # Ignore spaces and casing
    str1 = "".join(s1.lower().split())
    str2 = "".join(s2.lower().split())
    if len(str1) != len(str2):
        return False
        
    counts = {}
    for char in str1:
        counts[char] = counts.get(char, 0) + 1
    for char in str2:
        if char not in counts:
            return False
        counts[char] -= 1
        if counts[char] < 0:
            return False
            
    return all(val == 0 for val in counts.values())


if __name__ == "__main__":
    # Test assertions
    print("Testing count_vowels_consonants...")
    assert count_vowels_consonants("Hello World!") == (3, 7)
    assert count_vowels_consonants("123 Python!!!") == (1, 5)
    assert count_vowels_consonants("") == (0, 0)
    print("count_vowels_consonants passed!")

    print("\nTesting char_frequency...")
    assert char_frequency("aba") == {'a': 2, 'b': 1}
    assert char_frequency("") == {}
    print("char_frequency passed!")

    print("\nTesting is_palindrome...")
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome(" ") is True
    print("is_palindrome passed!")

    print("\nTesting are_anagrams...")
    assert are_anagrams("Listen", "Silent") is True
    assert are_anagrams("cat", "rat") is False
    assert are_anagrams("public relations", "crap built on lies") is True
    print("are_anagrams passed!")
    
    print("\nAll tests passed successfully!")
