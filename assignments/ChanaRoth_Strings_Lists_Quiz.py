# # MCON 141 — Strings and Lists Quiz
#
# Untimed quiz | 100 points
#
# Complete independently. Record your actual working time at the end; it is not graded.
#
# - Use Python 3 in Pyzo or IDLE.
# - Save and submit this completed .py file. Write explanations and observed test results in comments. Run each exercise and test your code. In Pyzo, use the # %% cell markers to run sections individually.
# - Use the methods and programming constructs already taught in class.
# - Expected outputs are examples, not implementation solutions.

# ## Reference — tools you already know
#
# - s[0], s[-1], len(s): First character, last character, length (check for empty input before indexing)
# - for ch in s, in: Visit characters; test membership (substring in a string, whole element in a list)
# - s.lower(), s.upper(), s.strip(): Return normalized text; save the result if needed
# - s.count(x), s.find(x): Count nonoverlapping occurrences; first index or -1
# - s.replace(old, new): Return text with replacements
# - s.split(): Return a list of whitespace-separated words
# - " / ".join(words): Return a string from a list of strings
# - items.append(x), items.remove(x), items.clear(): Modify a list; remove only an existing item
# - len(items), items[i], for item in items: Count, access and visit list elements
#
# Strings cannot be changed in place. Lists can. Assignment binds a variable to an object; reassignment does not change the old object. Use familiar functions, parameters, returns, loops, decisions and accumulators. No new Python features are needed. Punctuation remains part of a word unless the question explicitly says otherwise.
#
# For each programming problem:
# - Identify input and output.
# - Trace a small example by hand.
# - Write a short plan in the provided Markdown cell.
# - Implement and test your code.

# %%
# ## 1. Predict and explain — 10 points
#
# Problem
#
# Without running the code first, predict both printed values and explain why they differ. Then run to verify.
#
# Expected behavior
#
# Record prediction before execution. ['green'] , ['red','blue']

# Your plan / explanation
#
# - Input: none
# - Output: prints ['green'] and ['red', 'blue']
# - Approach: b = a makes b = the a's first list. a=['green'] binds a to a new list rather than mutating the original list, leaving b unchanged.

a = ["red", "blue"]
b = a
a = ["green"]
print(a)
print(b)

# Add and run your own tests here.
a = ["cat", "dog"]
b = a
a = ["fish"]
print(a)
print(b)

# %%
# ## 2. Normalize a code — 15 points
#
# Problem
#
# Write normalize_code(text) to remove surrounding whitespace, convert to uppercase and replace every space with an underscore. Return the result.
#
# Expected behavior
#
# "  blue moon  " → "BLUE_MOON"; "" → "".

# Your plan / explanation
#
# - Input: string of words (text)
# - Output: cleaned string that removes surrounding whitespace, converts to uppercase, and puts an uderscore by interior whitespace.
# - Approach: strip text with .strip, uppercase with .upper, and .replace ("","_".

def normalize_code(text):
    return text.strip().upper().replace(" ", "_")

# Add and run your own tests here.
print(normalize_code(" blue moon "))
print(normalize_code(" "))
print(normalize_code("Hello    you "))

# %%
# ## 3. Count qualifying words — 20 points
#
# Problem
#
# Write count_with_symbol(text, symbol) to return how many whitespace-separated words contain the given one-character symbol. Count each qualifying word once, even if the symbol appears several times. Comparison is case-sensitive.
#
# Expected behavior
#
# "a@b x @@ y", "@" → 2; "", "@" → 0.

# Your plan / explanation
#
# - Input: text, string of words. symbol, one-character string.
# - Output: A count to show how many whitespaced-separated words there are that contain symbol at least once, and case-sensitive.
# - Approach: set count = 0, splt text with .split, loop through each word and add 1 to counter whenever symbol is there. return count.

def count_with_symbol(text, symbol):
    count = 0
    for word in text.split():
        if symbol in word:
            count += 1
    return count

# Add and run your own tests here.
print(count_with_symbol("a@b x @@ y", "@"))
print(count_with_symbol("", "@"))
print(count_with_symbol("A!! !B! C@!N", "!"))
# %%
# ## 4. Collect words by ending — 20 points
#
# Problem
#
# Write ending_words(words, letter) to return a new list of nonempty words whose last character matches the given one-character letter, ignoring case. Preserve original spelling and order.
#
# Expected behavior
#
# ["Tea", "", "pizza", "DOG"], "A" → ["Tea", "pizza"]; [], "a" → [].

# Your plan / explanation
#
# - Input: list of strings(words), one-character string (letter)
# - Output: New list containing all nonempty strings from words whose last charcter matches letter. Keeping original spelling and order.
# - Approach: Create an emtpy list, normalize letters with .lower. loop through each word in words and check that len(words) > 0 (not empty) and append original word to reasult, return result.

def ending_words(words, letter):
    result = []
    for word in words:
        if len(word) > 0 and word[-1].lower() == letter.lower():
            result.append(word)
    return result

# Add and run your own tests here.
print(ending_words(["Tea", "", "pizza","Dog"], "A"))
print(ending_words([], "a"))
print(ending_words(["Happy", "excited", "yay", "hey"], "Y"))
# %%
# ## 5. Debug a counter — 15 points
#
# Problem
#
# The function should count words of length exactly three. Run it, record expected and actual output, explain the bug, correct it and test again.
#
# Expected behavior
#
# ["cat", "elephant", "dog"] → 2; [] → 0.

# Your plan / explanation
#
# - Input: list of strings, words.
# - Output: Number that shows how many strings in words have a len of 3.
# - Approach: for the above epected is 2 (cat and dog) but really only 1 comes. The bug is in total = 1, this just assigns total to always be 1. Change it to total += 1 so it becomes a counter in which everytime a three letter word is found, total adds 1 to running count.

def count_three(words):
    total = 0
    for word in words:
        if len(word) == 3:
            # original code/bug total = 1
            total += 1
    return total

print(count_three(["cat", "elephant", "dog"]))

# Add and run your own tests here.
print(count_three(["red", "yellow","blue"]))
print(count_three(["one", "two", "four", "six"]))

# %%
# ## 6. Select a candidate — 20 points
#
# Problem
#
# Write most_a(words) to return the word containing the greatest number of letter a characters, ignoring case. Keep the first word in a tie. If the list is empty return an empty string. If all words contain zero a characters, return the first word. Preserve original spelling.
#
# Expected behavior
#
# ["Pear", "BANANA", "papaya"] → "BANANA"; ["sky", "dog"] → "sky"; [] → "".

# Your plan / explanation
#
# - Input: list of strings, words
# - Output: The string in words with the most 'a' / 'A' characters or " " if words empty.
# - Approach: if len(words) == 0, return "". Otherwise, best_word = words[0] and best_count = words[0].lower().count('a'). Loop through each word in words, count its 'a' with .lower and .count, only when the current words count is greater than best_count. Return best_word.

def most_a(words):
    if len(words) == 0:
        return ""
    best_word = words[0]
    best_count = words[0].lower().count("a")

    for word in words:
        current_count = word.lower().count("a")
        if current_count > best_count:
            best_word = word
            best_count = current_count
    return best_word

# Add and run your own tests here.
print(most_a(["Pear", "BANANA", "papaya"]))
print(most_a(["sky", "dog"]))
print(most_a([]))
# ## Final question — not graded
#
# How much actual working time did you spend completing this quiz (excluding breaks)?
#
# Hours and minutes: ~1.5 hours
#
# Which question took the most time? (Optional)
