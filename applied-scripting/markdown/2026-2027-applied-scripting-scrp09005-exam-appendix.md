# SCRP09005 Applied Scripting: Exam Appendix 2026/2027

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] as_2026_27_exam_appendix][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-------------------------------------------|--------------------|---------------------|
| **Created** | Nov 18, 2026 - 13:52:20                   |                    |                     |
|             |                                           |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=928521>
[o-link]: <../pdf/2026-2027-applied-scripting-scrp09005-exam-appendix.pdf>
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[png-link]: <../png/2026-2027-applied-scripting-scrp09005-exam-appendix.md>

---

## APPENDICES

## Appendix I(a) Commonly Used Python Functions

| Function     | Description                                               |
|--------------|-----------------------------------------------------------|
| float(value) | Convert the `value` to a floating-point number (decimal). |
| int(value)   | Convert the `value` to an integer.                        |
| len(str)     | Return the number of characters in the string `str`.      |
| str(value)   | Create a new string from the `value`.                     |

## Appendix I(b) Python String Methods

| Method              | Description                                                                    |
|---------------------|--------------------------------------------------------------------------------|
| str.count(sub)      | Return the number of non-overlapping occurrences of substring `sub`.           |
| str.capitalize()    | Return a capitalized version of the string.                                    |
| str.endswith(sub)   | Returns `True` if the string ends with `sub`, `False` otherwise.               |
| str.find(sub)       | Return the lowest index in the string where substring `sub` is found.          |
| str.index(sub)      | Return the lowest index in the string where substring `sub` is found.          |
| str.isalnum()       | Returns `True` if the string is an alpha-numeric string, `False` otherwise.    |
| str.isalpha()       | Returns `True` if the string is an alphabetic string, `False` otherwise.       |
| str.isdigit()       | Returns `True` if the string is a digit string, `False` otherwise.             |
| str.islower()       | Returns `True` if the string is a lowercase string, `False` otherwise.         |
| str.isupper()       | Return `True` if the string is an uppercase string, `False` otherwise.         |
| str.lower()         | Return a copy of the string converted to lowercase.                            |
| str.split(sep)      | Return a list of the words in the string, using `sep` as the delimiter string. |
| str.startswith(sub) | Returns `True` if the string starts with sub, `False` otherwise.               |
| str.strip()         | Return a copy of the string with leading and trailing whitespace removed.      |
| str.title()         | Return a version of the string where each word is *title-cased*.               |
| str.upper()         | Return a copy of the string converted to uppercase.                            |

### Additional String Features

| Method         | Description                                                                                          |
|----------------|------------------------------------------------------------------------------------------------------|
| str[begin:end] | Returns a string with the characters of `str` from index `begin` up to but not including index `end` |
| str[::-1]      | Returns a copy of `str` with the characters in reverse order                                         |
| reversed(str)  | Return a reverse iterator over the values of the string `str`                                        |

## Appendix II(a). random Module Reference

| Function           | Description                                                             |
|--------------------|-------------------------------------------------------------------------|
| choice(sequence)   | Choose and return a random element from the `sequence`.                 |
| sample(sequence,k) | Choose and return `k` unique random elements from the `sequence`.       |
| shuffle(values)    | Shuffle list `values` in place, and return `None`.                      |
| randint(a,b)       | Return random integer in the range `[a, b]`, including both end points. |

## Appendix II(b). Data Structures Reference

## Lists

| Functions         | Description                                                                                                     |
|-------------------|-----------------------------------------------------------------------------------------------------------------|
| len(my_list)      | Returns the number of items in the list.                                                                        |
| sum(my_list)      | Returns the total of the numbers in the list. (All items must be numeric).                                      |
| min(my_list)      | Returns the minimum value or the item that is first alphabetically.                                             |
| max(my_list)      | Returns the maximum value or the item that is last alphabetically.                                              |
| sorted(my_list)   | Returns a new list with the items sorted in ascending order. reverse=True returns the list in descending order. |
| reversed(my_list) | Returns an iterator which accesses the items of the list in reverse.                                            |

| Method                | Description                                                                                  |
|-----------------------|----------------------------------------------------------------------------------------------|
| my_list.append(value) | Appends value to the end of the list.                                                        |
| my_list.clear()       | Removes all items from the list.                                                             |
| my_list.copy()        | Returns a copy of the list.                                                                  |
| my_list.count(value)  | Returns the number of occurrences of value in the list.                                      |
| my_list.index(value)  | Returns the first index of value. Raises ValueError if value is not in the list.             |
| my_list.pop(index)    | Removes and returns the item at index (default last).                                        |
| my_list.remove(value) | Removes the first occurrence of value in the list.                                           |
| my_list.reverse()     | Reverses the order of the items, in place.                                                   |
| my_list.sort()        | Sort the list in ascending order, in place. reverse=True sorts the list in descending order. |

## Sets

| Method               | Description                                                                                  |
|----------------------|----------------------------------------------------------------------------------------------|
| my_set.add(elem)     | Add element elem to the set.                                                                 |
| my_set.clear()       | Removes all items from the set.                                                              |
| my_set.copy()        | Returns a copy of the set.                                                                   |
| my_set.discard(elem) | Removes element elem from the set if it is present.                                          |
| my_set.pop()         | Removes and returns an arbitrary element from the set.                                       |
| my_set.remove(elem)  | Removes element elem from the set if it is present. Raises a KeyError if elem not in the set |

| Method                                     | Description                                                                            |
|--------------------------------------------|----------------------------------------------------------------------------------------|
| my_set.union(other)                        | Returns a new set with the elements from the my_set and the values of other            |
| my_set.update(other)                       | Updates my_set, adding the values of other as elements                                 |
| my_set.intersection(other)                 | Returns a new set with the elements common to my_set and other                         |
| my_set.intersection_update(oth er)         | Updates my_set, keeping only elements found in it and other                            |
| my_set.difference(other)                   | Returns a new set with the elements in my_set that are not in other                    |
| my_set.difference _update(other)           | Updates my_set, removing the elements found in other                                   |
| my_set.symmetric_difference(ot her)        | Returns a new set with the elements in either my_set or other but not in both          |
| my_set.symmetric_difference_up date(other) | Updates my_set, keeping only elements found in either my_set or other, but not in both |

| Operation            | Operator | Operator | Operator | Update Operator | Update Operator | Update Operator |
|----------------------|----------|----------|----------|-----------------|-----------------|-----------------|
| Union                | a        | &#124;   | b        | a               | &#124;=         | b               |
| Intersection         | a        | &        | b        | a               | &=              | b               |
| Difference           | a        | -        | b        | a               | -=              | b               |
| Symmetric Difference | a        | ^        | b        | a               | ^=              | b               |

| Method                       | Description                                                         |
|------------------------------|---------------------------------------------------------------------|
| dict.clear()                 | Remove all the items from the dictionary.                           |
| dict.get(key,default)        | Return the value for key if key is in the dictionary, else default. |
| dict.items()                 | Return a set-like object providing a view on the dictionary items.  |
| dict.keys()                  | Return a set-like object providing a view on the dictionary keys.   |
| dict.pop(key,default)        | Remove specified key and return the corresponding value.            |
| dict.popitem()               | Remove and return the most recently inserted (key, value) pair      |
| dict.setdefault(key,default) | Insert key with a value of default if key is not in the dictionary  |
| dict.update(dict2)           | Update the dictionary using the dictionary dict2.                   |
| dict.values()                | Return a set-like object providing a view on the dictionary keys.   |

## Appendix II(c). time Module Reference

| Function          | Description                                          |
|-------------------|------------------------------------------------------|
| perf_counter()    | Performance counter for benchmarking.                |
| perf_counter_ns() | Performance counter for benchmarking as nanoseconds. |

## Appendix III. Matplotlib Reference

Importing: The API matplotlib.pyplot is usually imported using the alias plt.

| Method         | Description                                                                                                         |
|----------------|---------------------------------------------------------------------------------------------------------------------|
| plt.subplots() | Used to create a Figure and Axes, with optional dimensions (rows,cols) and keyword argument figsize=(width,height). |
| plt.show()     | Display the Figure.                                                                                                 |

| Method                | Description                     |
|-----------------------|---------------------------------|
| fig.suptitle()        | Display a title for the Figure. |
| fig.savefig(filename) | Save the current figure.        |

| Method                 | Description                                                                                           |
|------------------------|-------------------------------------------------------------------------------------------------------|
| ax.bar(labels,values)  | Display a vertical bar chart of the values using the labels.                                          |
| ax.barh(labels,values) | Display a horizontal bar chart of the values using the labels.                                        |
| ax.boxplot(x)          | Display a box plot of the x values. Keyword Arguments: tick_labels, showmeans, meanline, orientation. |
| ax.hist(values,bins)   | Display a histogram of the values using the bins. Keyword argument edgecolor="colour"                 |
| ax.pie(values,labels)  | Display a pie chart of the x values using the labels. Keyword argument autopct="format"               |
| ax.plot(x,y)           | Display a line plot of the y values against the x values.                                             |
| ax.scatter(x,y)        | Display a scatter plot of the y values against the x values.                                          |
| ax.set_title(title)    | Set a title for the visualisation on this Axes.                                                       |
| ax.set_xlabel()        | Set a label on the x-axis.                                                                            |
| ax.set_ylabel()        | Set a label on the y-axis.                                                                            |
| ax.set_xticks()        | Set the tickmarks on the x-axis.                                                                      |
| ax.set_yticks()        | Set the tickmarker on the y-axis.                                                                     |
| ax.set_xticklabels()   | Set the labels for the tickmarks on the x-axis.                                                       |
| ax.set_yticklabels()   | Set the labels for the tickmarks on the y-axis.                                                       |
| ax.violinplot(x)       | Display a violin plot of the x values. Keyword Arguments: showmeans, showmedians, orientation.        |

## Appendix IV(a) Regular Expressions

Regular Expression Synax

![Image](images/as-2026-27-exam-appendix-m-r928521/image-001.png)

## Appendix IV(b) Python's re Module

| Method             | Description                                                                                                                                                                                                                                                                                 |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| compile(r, f)      | Compile a regular expression r into a regular expression object. The expression's behaviour can be modified by specifying a flags value f.                                                                                                                                                  |
| findall(r, s, f)   | Returns all nonoverlapping matches of regex r in string s (influenced by the flags f if given). If the regex has captures, each match is returned as a tuple of captures.                                                                                                                   |
| finditer(r, s, f)  | Returns a match object for each nonoverlapping match of regex r in string s (influenced by the flags f if given)                                                                                                                                                                            |
| match(r, s, f)     | Returns a match object if the regex r matches at the start of string s (influenced by the flags f if given); otherwise, returns None                                                                                                                                                        |
| fullmatch(r, s, f) | Returns a match object if the regex r matches all of the string s (influenced by the flags f if given); otherwise, returns None                                                                                                                                                             |
| search(r, s, f)    | Returns a match object if the regex r matches anywhere in string s (influenced by the flags f if given); otherwise, returns None                                                                                                                                                            |
| split(r, s, m, f)  | Returns the list of strings that results from splitting string s on every occurrence of regex r doing up to m splits (or as many as possible if no m is given, and influenced by flags f if given). If the regex has captures, these are included in the list between the parts they split. |
| sub(r, x, s, m, f) | Returns a copy of string s with every (or up to m if given, and influenced by flags f if given) match of regex r replaced with x-this can be a string or a function.                                                                                                                        |
| match.group(g)     | Returns the numbered or named capture group g.                                                                                                                                                                                                                                              |

| Flag                  | Meaning                                                                                                                                    |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| re.A or re.ASCII      | Makes \b, \B, \s, \S, \w, and \W assume that strings are ASCII; the default is for these shorthands to depend on the Unicode specification |
| re.I or re.IGNORECASE | Makes the regex match case-insensitively                                                                                                   |
| re.M or re.MULTILINE  | Makes ^ match at the start and after each newline and $ match before each newline and at the end                                           |
| re.S or re.DOTALL     | Makes . match every character including newlines                                                                                           |
| re.X or re.VERBOSE    | Allows whitespace and comments to be included                                                                                              |

## [END OF APPENDICES]
