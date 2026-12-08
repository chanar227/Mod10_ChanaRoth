# Both the ipynb file and the py file are the same, please choose only one file to submit
# # MCON 141 — Strings and Lists Homework
# YOUR NAME HERE : Chana Roth
#
# Homework | Target: 120 minutes for a proficient student
#
# Work progressively. The final problems combine earlier skills in new ways.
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
# ## 1. Warm-up: repair a label — 10 min
#
# Problem
#
# Given label = "  ROOM-7  ", create a cleaned lowercase label, replace the hyphen with a space, and display the first and last characters and the length of the final label. Also display the original label unchanged.
#
# Expected behavior
#
# Final label: room 7; first: r; last: 7; length: 6.

# Your plan / explanation
#
# - Input: a string variable (label) with extra spaces, uppercase letters, and hyphen: ROOM-7
# - Output: room 7, printed cleanly with no spaces, upprcase letters, or hyphen. Print first letter, last, and original length.
# - Approach: keep label (strings are immutable), create a clean variable with .strip - no spaces, .lower- lowercase letters, .replace("-", " "). Then use len(cleaned) for length, cleaned[0] = first letter, cleaned[-1]=last. Finally, print with f-string.

label = "  ROOM-7  "
# Your code here
cleaned = label.strip().lower().replace("_", " ")

if len(cleaned) > 0:
    first = cleaned[0]
    last = cleaned[-1]
    length = len(cleaned)
    print(f"Final label: {cleaned}; first: {first}; last: {last}; length; {length}.")
else:
    print("Final Label is empty.")


print(f"Original label: {label}.")


# Add and run your own tests here.

test_label = "   ROOM-103   "
cleaned_test = test_label.strip().lower().replace("-"," ")
print(f"Final label: {cleaned_test}; first: {cleaned_test[0]}; last: {cleaned_test[-1]}; length; {len(cleaned_test)}.")
print(f"Original Label: {test_label}.")

# %%
# ## 2. Inspect a message — 10 min
#
# Problem
#
# Write inspect_message(text) to return the index of the first ! and the number of ? characters. Return both values.
#
# Expected behavior
#
# "Hi?! Really?" → (3, 2); "Hello" → (-1, 0).

# Your plan / explanation
#
# - Input: a string named text.
# - Output: index of first '!', nad count of '?'
# - Approach: To find first index, use text.find("!") and text text.count("?")

def inspect_message(text):
    first = text.find("!")
    Qm_count = text.count("?")
    return first, Qm_count

# Add and run your own tests here.
print(inspect_message("Hi?! Really?")) #(3, 2)
print(inspect_message("Hello")) #(-1, 0)
print(inspect_message("Wow! Why?!")) #(3, 1)
# %%
# ## 3. Build a display label — 15 min
#
# Problem
#
# Write make_label(text) to split a phrase into words, convert each word to uppercase, collect the converted words in a new list, and return a string with  /  between words. Do not change the original text.
#
# Expected behavior
#
# "  blue   sky " → "BLUE / SKY"; "" → "".

# Your plan / explanation
#
# - Input: string named text.
# - Output: uppercase words separated by "/"
# - Approach: Use .split to split text into list of words, loop through each word to uppercase and append to new list.

def make_label(text):
    words = text.split()
    upper_words = []
    for word in words:
        upper_words.append(word.upper())
    return " / ". join(upper_words)

# Add and run your own tests here.
print(make_label("  blue   sky   "))
print(make_label(" "))
# %%
# ## 4. Count words with a particular beginning — 15 min
#
# Problem
#
# Write count_starting(words, letter) to count nonempty words whose first character matches the given letter, ignoring case. The letter argument is always one character.
#
# Expected behavior
#
# ["Apple", "", "ant", "pear"], "A" → 2; [], "a" → 0.

# Your plan / explanation
#
# - Input: list of strings (words) and a single letter string (letter)
# - Output: An integer count of nonempty words, starting with the given letter.
# - Approach: use .lower to convert letters to lowercase. loop through words to check word is not empty (len(word > 0) and compare word[0] to main letter. use a counter.

def count_starting(words, letter):
    main = letter.lower()
    count = 0
    for word in words:
        if len(word) > 0 and word[0].lower() == main:
            count  += 1
    return count

# Add and run your own tests here.
print(count_starting(["Apple", "", "ant", "pear"], "A"))
print(count_starting([], "a"))

# %%
# ## 5. Find the shortest eligible word — 15 min
#
# Problem
#
# Write shortest_eligible(words) to return the shortest word containing at least three characters. Keep the first in a tie. Return an empty string if none qualify.
#
# Expected behavior
#
# ["I", "garden", "cat", "dog"] → "cat"; ["a", "to"] → "".

# Your plan / explanation
#
# - Input: list of strings named words
# - Output: shortest string with at least 3 letters, or "" if none work.
# - Approach: find shortest (at least 3 letter) word startin as " ". loop through words, len(word) >= 3 and either shortest = "" or len(word) < len(shortest).
def shortest_eligible(words):
    shortest = ""
    for word in words:
        if len(word) >= 3:
            if shortest == "" or len(word) < len(shortest):
                shortest = word

    return shortest
# Add and run your own tests here.
print(shortest_eligible(["I", "garden", "cat", "dog"]))
print(shortest_eligible(["a", "to"]))
# %%
# ## 6. Debug a word cleaner — 15 min
#
# Problem
#
# The function should return a new list containing lowercase versions of all nonempty cleaned entries. Run the buggy code. Record expected and actual output, trace the variables using print or Pyzo, explain the cause, and correct it. Test an empty list too.
#
# Expected behavior
#
# [" A ", " ", " B "] → ["a", "b"].

# Your plan / explanation
#
# - Input: list of strings named entries
# - Output: new list of cleaned, lowercase, non-empty strings.
# - Approach: entry.strip() deos not modify entry on its own. so put entry.strip in a new variable(cleaned), check cleaned is not empty, and append cleaned.lower.
# - Bug: Expected ["a", "b"] However, bug code returned [' a ', ' ', ' b '] becuase entry.strip was not assigned a variable.

def clean_entries(entries):
    result = []
    for entry in entries:
        # original bug was entry.strip(), add a variabe.
        cleaned = entry.strip()
        if cleaned != "":
            result.append(cleaned.lower())
    return result

print(clean_entries([" A ", " ", " B "]))

# Add and run your own tests here.
print(clean_entries([]))
print(clean_entries([" ", "Hello", " "]))

# %%
# ## 7. Create a guest list without duplicates — 20 min
#
# Problem
#
# Write unique_guests(text) to split a whitespace-separated string of names, normalize each to lowercase, and return a list containing each name only once, in first-appearance order. Use membership and append.
#
# Expected behavior
#
# "Mia Ava MIA Leo ava" → ["mia", "ava", "leo"]; "" → [].

# Your plan / explanation
#
# - Input: A whitespace-separated string of names (text)
# - Output: List of lowercase names in the order they first appeared.
# - Approach: Split text (.split()) into separate words, loop through each name, change to lowercase, check its not in list before appending.

def unique_guests(text):
    names = text.split()
    unique = []
    for name in names:
        lower_name = name.lower()
        if lower_name not in unique:
            unique.append(lower_name)
    return unique


# Add and run your own tests here.
print(unique_guests("Mia Ava MIA Leo ava"))
print(unique_guests(" "))
# %%
# ## 8. Build a guest-list report — 20 min
#
# Problem
#
# Write main() to repeatedly ask for a guest list until it contains at least one name. Call your unique_guests function. Ask for a one-character initial (repeat until the stripped input has length 1). Call count_starting and shortest_eligible using the unique list. Display the unique names joined with commas, the number of unique guests, the count matching the initial, and the shortest eligible name (or a clear message if none). Test with two different inputs, including invalid input.
#
# Expected behavior
#
# Names: Mia Ava MIA Leo; initial: m → mia, ava, leo; total 3; matching 1; shortest eligible mia.

# Your plan / explanation
#
# - Input: User input, for a guest list string and a single-character initial.
# - Output: Printed report showing comma-separated unique guests, total count, count matching the initial, and the shortest eligible name.
# - Approach: Use while loop to keep asking for guest until a non-empty list is returned. Use second while loop to ask for initial until length is 1. call bothfunctions and print results.

def main():
    guests = []
    while len(guests) == 0:
        raw_input = input("Enter guest names: ")
        guests = unique_guests(raw_input)

    initial = ""
    while len(initial) != 1:
        initial = input("Enter a one-character initial: ").strip()

    match_count = count_starting(guests, initial)
    shortest = shortest_eligible(guests)

    print("Unique guests: ", ", ".join(guests))
    print("Total unique guests: ", len(guests))
    print("Matching initial:", match_count)

    if shortest != "":
        print("Shortest eligible name:", shortest)
    else:
        print("Shortes eligible name: None")



# Uncomment when ready:
main()

# Add and run your own tests here.
#Test 1:
# Enter guest names: LEO, mia, Leo, Dave, Debbie
# Enter a one-character initial: d
# unique guests: leo, mia, dave, debbie
# Total unique guests: 4
# matching initial: 2
# shortest eligible name: leo
#Test 2:
# Enter guest names: Zach daniel Clara KAte
# Enter a one-character initial: z
# unique guests: zach, daniel, clara, kate
# Total unique guests: 4
# matching initial: 1
# shortest eligible name: zach


# How much time did you spend on this topic ? ~2.5 hours
# How do you feel about the topic of Strings ? I feel comftorable with string methods like strip, join, split, etc. However, combining everything, also with loops and functions, took some extra time to get through.
