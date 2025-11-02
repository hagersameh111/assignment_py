def main():
    text = input("Enter some text: ").lower().strip()
    reversed_word = ""

    # Count char
    char_count = sum(1 for ch in text if not ch.isspace())
    char_count2 = len(text)

   
    words = text.split()
    word_count = len(words)

    # reverse 
    for char in text:
        reversed_word = char + reversed_word

    # Palindrome 
    if text == reversed_word:
        print("Palindrome")
    else:
        print("Not a palindrome")

    # Frequency Dictionary 
    freq = {}
    for ch in text:
        if not ch.isspace():  
            freq[ch] = freq.get(ch, 0) + 1

    # Find the most common characters
    max_freq = max(freq.values(), default=0)
    most_common = [ch for ch, count in freq.items() if count == max_freq]

  
    print("Reversed text:", reversed_word)
    print("Word count:", word_count)
    print("Character count (excluding spaces and newlines):", char_count)
    print("Total character count (including spaces):", char_count2)
    print("Character frequency:", freq)
    print(f"Most common character(s): {', '.join(most_common)} (appears {max_freq} times)")


main()
