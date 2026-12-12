import string
import random


def test_question(number, description, test):
    try:
        result = test()
        status = "PASS" if result else "FAIL"
        print(f"Question {number:02}: [{status}] {description}")
        return result
    except Exception as error:
        print(f"Question {number:02}: [FAIL] {description} - {error}")
        return False


def run_tests():
    results = []

    # Q1: Create an empty list
    results.append(test_question(
        1, "Answer (b): new list() is invalid Python syntax",
        lambda: compile("my_numbers = new list()", "<test>", "exec")
        if False else test_invalid_list_syntax()
    ))

    # Q2: Loop while there are fewer than 6 items
    results.append(test_question(
        2, "Answer (c): while len(my_numbers) < 6",
        lambda: len([1, 2, 3]) < 6
    ))

    # Q3: Check whether a number is in a list
    results.append(test_question(
        3, "Answer (a): if number in my_numbers",
        lambda: 3 in [1, 2, 3, 4, 5]
    ))

    # Q4: Append a number to the end of a list
    def test_append():
        my_numbers = [1, 2, 3]
        my_numbers.append(4)
        return my_numbers == [1, 2, 3, 4]

    results.append(test_question(
        4, "Answer (a): my_numbers.append(number)",
        test_append
    ))

    # Q5: Return a sorted copy
    def test_sorted_copy():
        my_numbers = [3, 1, 2]
        result = sorted(my_numbers)
        return result == [1, 2, 3] and my_numbers == [3, 1, 2]

    results.append(test_question(
        5, "Answer (d): sorted(my_numbers)",
        test_sorted_copy
    ))

    # Q6: Sort a list in place
    def test_sort_in_place():
        my_numbers = [3, 1, 2]
        my_numbers.sort()
        return my_numbers == [1, 2, 3]

    results.append(test_question(
        6, "Answer (b): my_numbers.sort()",
        test_sort_in_place
    ))

    # Q7: Create a list containing numbers 1 to 47
    def test_range():
        all_numbers = list(range(1, 48))
        return (
            len(all_numbers) == 47
            and all_numbers[0] == 1
            and all_numbers[-1] == 47
        )

    results.append(test_question(
        7, "Answer (a): list(range(1, 48))",
        test_range
    ))

    # Q8: Select a random item from a list
    def test_choice():
        all_numbers = list(range(1, 48))
        selected = random.choice(all_numbers)
        return selected in all_numbers

    results.append(test_question(
        8, "Answer (a): choice(all_numbers)",
        test_choice
    ))

    # Q9: Find the index of a value
    def test_index():
        all_numbers = list(range(1, 48))
        random_number = 25
        return all_numbers.index(random_number) == 24

    results.append(test_question(
        9, "Answer (a): all_numbers.index(random_number)",
        test_index
    ))

    # Q10: Remove and return the item at an index
    def test_pop():
        all_numbers = list(range(1, 48))
        index = 24
        new_number = all_numbers.pop(index)
        return new_number == 25 and 25 not in all_numbers

    results.append(test_question(
        10, "Answer (d): new_number = all_numbers.pop(index)",
        test_pop
    ))

    # Q11: Shuffle a list
    def test_shuffle():
        all_numbers = list(range(1, 48))
        original = all_numbers.copy()
        random.shuffle(all_numbers)
        return (
            len(all_numbers) == len(original)
            and sorted(all_numbers) == original
        )

    results.append(test_question(
        11, "Answer (c): shuffle(all_numbers)",
        test_shuffle
    ))

    # Q12: Get the first six values
    def test_slice():
        all_numbers = list(range(1, 48))
        return all_numbers[:6] == [1, 2, 3, 4, 5, 6]

    results.append(test_question(
        12, "Answer (d): all_numbers[:6]",
        test_slice
    ))

    # Q13: Create 26 zeroes
    def test_frequencies():
        frequencies = [0] * 26
        return len(frequencies) == 26 and all(x == 0 for x in frequencies)

    results.append(test_question(
        13, "Answer (c): frequencies = [0] * 26",
        test_frequencies
    ))

    # Q14: Find the index of a lowercase letter
    def test_letter_index():
        ascii_lowercase = string.ascii_lowercase
        letter = "c"
        index = ascii_lowercase.find(letter)
        return index == 2

    results.append(test_question(
        14, "Answer (a): ascii_lowercase.find(letter)",
        test_letter_index
    ))

    # Q15: Increment a frequency
    def test_increment():
        frequencies = [0] * 26
        index = 2
        frequencies[index] += 1
        return frequencies[index] == 1

    results.append(test_question(
        15, "Answer (d): frequencies[index] += 1",
        test_increment
    ))

    # Q16: Count each letter, ignoring case
    def test_letter_frequencies():
        paragraph = (
            "In a hole in the ground there lived a hobbit. "
            "Not a nasty, dirty, wet hole."
        )
        ascii_lowercase = string.ascii_lowercase
        frequencies = [
            paragraph.lower().count(x)
            for x in ascii_lowercase
        ]
        return (
            len(frequencies) == 26
            and frequencies[0] > 0
            and frequencies[1] > 0
        )

    results.append(test_question(
        16, "Answer (c): count each lowercase letter",
        test_letter_frequencies
    ))

    # Q17: Create a single-element tuple
    def test_tuple():
        begin = (1,)
        return isinstance(begin, tuple) and begin == (1,)

    results.append(test_question(
        17, "Answer (c): begin = (1,)",
        test_tuple
    ))

    # Q18: Select a random item from a tuple
    def test_tuple_choice():
        vowels = ("a", "e", "i", "o", "u")
        selected = random.choice(vowels)
        return selected in vowels

    results.append(test_question(
        18, "Answer (d): random.choice(vowels)",
        test_tuple_choice
    ))

    # Q19: Add an item to a set
    def test_set_add():
        unique = {"a", "e", "i", "o", "u"}
        unique.add("y")
        return "y" in unique

    results.append(test_question(
        19, "Answer (c): unique.add('y')",
        test_set_add
    ))

    # Q20: Create a list of unique characters
    def test_unique_characters():
        paragraph = "hello world"
        contents = list(set(paragraph))
        return (
            len(contents) == len(set(paragraph))
            and set(contents) == set(paragraph)
        )

    results.append(test_question(
        20, "Answer (b): contents = list(set(paragraph))",
        test_unique_characters
    ))

    print("\n" + "=" * 55)
    passed = sum(results)
    total = len(results)
    print(f"RESULT: {passed}/{total} tests passed")
    print("=" * 55)


def test_invalid_list_syntax():
    try:
        compile("my_numbers = new list()", "<test>", "exec")
    except SyntaxError:
        return True
    return False


if __name__ == "__main__":
    run_tests()
