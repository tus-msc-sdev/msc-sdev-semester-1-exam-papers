# Visualisation with matplotlib: Solution

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File     | [![md] Questions][q-link] | [![md] Solution][s-link] | [![moodle]][m-link] |
|----------|---------------------------|--------------------------|---------------------|
| **Copy** | Solution / saved review   |                          |                     |

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[py]: https://the-moodler.github.io/assets/v/latest/file-icons/p/py-16.png
[java]: https://the-moodler.github.io/assets/v/latest/file-icons/j/java-16.png
[ipynb]: https://the-moodler.github.io/assets/v/latest/file-icons/i/ipynb-16.png
[csv]: https://the-moodler.github.io/assets/v/latest/file-icons/c/csv-16.png
[txt]: https://the-moodler.github.io/assets/v/latest/file-icons/t/txt-16.png
[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[zip]: https://the-moodler.github.io/assets/v/latest/file-icons/z/zip-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png

[q-link]: <week-08-matplotlib-quiz-paper.md>
[s-link]: <week-08-matplotlib-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928477>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

1. In Applied Scripting, you must use the object-oriented interface to matplotlib. This involves the following code: `fig, ax = plt.subplots()` What does `fig` represent?
   - [ ] (a) A function that creates and returns a new plot
   - [ ] (b) An object that represents a single plotting area
   - [ ] (c) A subplot within a figure that contains the actual data visualization
   - [ ] (d) A module used to configure figure settings globally
   - [x] (e) An object that acts as a container for all plot elements

   The correct answer is: An object that acts as a container for all plot elements

2. In the following code: `fig, ax = plt.subplots()` What does `ax` represent?
   - [x] (a) An object that represents a single plotting area for data visualization
   - [ ] (b) An object that acts as a container for all plot elements
   - [ ] (c) A object that represents the y-axis
   - [ ] (d) A object that represents the x-axis
   - [ ] (e) An array of objects each of which corresponds to a subplot

   The correct answer is: An object that represents a single plotting area for data visualization

3. In the following code: `fig, axs = plt.subplots(3)` What does `axs` represent?
   - [ ] (a) An object that acts as a container for all plot elements
   - [ ] (b) An object that represents a single plotting area for data visualization
   - [x] (c) An array of objects each of which corresponds to a subplot in 3 rows and 1 column
   - [ ] (d) An array of objects each of which corresponds to a subplot in 1 row and 3 columns
   - [ ] (e) An array of objects each of which corresponds to a subplot in 3 rows and 2 columns

   The correct answer is: An array of objects each of which corresponds to a subplot in 3 rows and 1 column

4. After the following code: `fig, axs = plt.subplots(3)` how would you access the very first subplot (visualization) object?
   - [ ] (a) `axs[0,0]`
   - [ ] (b) `axs[1]`
   - [ ] (c) `axs`
   - [ ] (d) `axs[0][0]`
   - [x] (e) `axs[0]`

   The correct answer is: `axs[0]`

5. In the following code: `fig, axs = plt.subplots(4,2)` What does `axs` represent?
   - [x] (a) An array of objects each of which corresponds to a subplot in 4 rows and 2 columns
   - [ ] (b) An object that represents a single plotting area for data visualization
   - [ ] (c) An array of objects each of which corresponds to a subplot in 8 rows and 1 column
   - [ ] (d) An object that acts as a container for all plot elements
   - [ ] (e) An array of objects each of which corresponds to a subplot in 2 rows and 4 columns

   The correct answer is: An array of objects each of which corresponds to a subplot in 4 rows and 2 columns

6. After the following code: `fig, axs = plt.subplots(4,2)` how would you access the subplot at row 1, column 2?
   - [ ] (a) `axs[12]`
   - [ ] (b) `axs[1][2]`
   - [ ] (c) `axs[2,1]`
   - [ ] (d) `axs[2][1]`
   - [x] (e) `axs[1,2]`

   The correct answers are: `axs[1,2]`, `axs[2][1]`, `axs[2,1]`, `axs[1][2]`, `axs[12]`

7. The variable `data_list` contains a list of numbers representing data values. Which of the following is the correct code to create a line plot of the values with the axes object `ax`?
   - [ ] (a) `ax.line(data_list)`
   - [ ] (b) `ax.plot(data_list.values())`
   - [ ] (c) `ax.line(data_list.values())`
   - [x] (d) `ax.plot(data_list)`
   - [ ] (e) `ax.lineplot(data_list)`

   The correct answer is: `ax.plot(data_list)`

8. Given an Axes variable `ax` representing a visualisation subplot, what is the correct code to create a scatter plot using the lists `x_values` and `y_values`?
   - [ ] (a) `fig.plot(x_values, y_values)`
   - [ ] (b) `fig.scatter(x_values, y_values)`
   - [ ] (c) `ax.scatterplot(x_values, y_values)`
   - [ ] (d) `ax.plot(x_values, y_values)`
   - [x] (e) `ax.scatter(x_values, y_values)`

   The correct answer is: `ax.scatter(x_values, y_values)`

9. Given an Axes variable `ax` representing a visualisation subplot, and the variable `values` containing a list of numbers, what is the correct code to generate a histogram using these values, with 10 bins (intervals)?
   - [x] (a) `ax.hist(values)`
   - [ ] (b) `ax.hist(bins=values)`
   - [ ] (c) `ax.hist(values=bins)`
   - [ ] (d) `ax.hist(values,bins=[10])`
   - [ ] (e) `ax.hist(values=10)`

   The correct answers are: `ax.hist(values)`, `ax.hist(values=10)`

10. The variable `values` has a maximum value of 4.5. What does the following list comprehension return? `[ i for i in range(int(max(values))+2)]`
    - [x] (a) A list of the numbers [0, 1, 2, 3, 4, 5]
    - [ ] (b) A list of the numbers [1, 2, 3, 4]
    - [ ] (c) A list of the numbers [0, 1, 2, 3, 4, 5, 6]
    - [ ] (d) A list of the numbers [1, 2, 3, 4, 5]
    - [ ] (e) A list of the numbers [0, 1, 2, 3, 4]

    The correct answer is: A list of the numbers [0, 1, 2, 3, 4, 5]

11. Given an Axes variable `ax` representing a visualisation subplot, the variable `values` containing a list of numbers, and the variable `intervals` representing the list of bins, what is the correct code to generate a histogram using these values and bins (intervals)?
    - [x] (a) `ax.hist(values,intervals)`
    - [ ] (b) `ax.hist(bins,values)`
    - [ ] (c) `ax.hist(intervals,values)`
    - [ ] (d) `ax.hist(values=bins)`
    - [ ] (e) `ax.hist(values,bins)`

    The correct answer is: `ax.hist(values,intervals)`

12. Given an Axes variable `ax` representing a visualisation subplot, and a dictionary `data` that contains key-value pairs representing a name and a number associated with that name. What's the correct code to create a pie chart using this data, with the names as labels?
    - [ ] (a) `ax.pie(data.values())`
    - [ ] (b) `ax.pie(data.values(), data.keys())`
    - [ ] (c) `ax.pie(labels=data.keys(), data.values())`
    - [ ] (d) `ax.pie(data.keys(), data.values())`
    - [x] (e) `ax.pie(data.values(), labels=data.keys())`

    The correct answer is: `ax.pie(data.values(), labels=data.keys())`

13. In a pie chart, what is the correct code for the keyword argument `autopct` to display the percentage associated with each segment, to 1 decimal place including a % sign?
    - [ ] (a) `autopct=".1f%%"`
    - [ ] (b) `autopct=".1f%"`
    - [ ] (c) `autopct=".1f"`
    - [x] (d) `autopct="%.1f%%"`
    - [ ] (e) `autopct="%.1f%"`

    The correct answer is: `autopct="%.1f%%"`

14. Given an Axes variable `ax` representing a visualisation subplot, and a dictionary `data` that contains key-value pairs representing a name and a number associated with that name. What's the correct code to create a horizontal bar chart using this data, with the names as labels?
    - [ ] (a) `ax.bar(data.keys(), data.values())`
    - [ ] (b) `ax.barh(data.values(),data.keys())`
    - [x] (c) `ax.barh(data.keys(),data.values())`
    - [ ] (d) `ax.barv(data.values())`
    - [ ] (e) `ax.bar(data.keys(),data.values())`

    The correct answer is: `ax.barh(data.keys(),data.values())`

15. A program includes an Axes variable `ax` representing a visualisation subplot, and a dictionary `data` that contains key-value pairs representing a name and a number associated with that name.

    A programmer wants to display the values at the ends of the bars in a horizontal bar chart.

    Given the following for loop code, what's the correct code to display the values at the ends of the bars?

    `for index, value in enumerate(data.values()):`
    - [x] (a) `ax.text(value,index,str(value))`
    - [ ] (b) `ax.text(value,index,value)`
    - [ ] (c) `ax.text(str(value),index,str(value))`
    - [ ] (d) `ax.text(index,str(value),value)`
    - [ ] (e) `ax.text(index,value, str(value))`

    The correct answers are: `ax.text(value,index,str(value))`, `ax.text(value,index,value)`, `ax.text(str(value),index,str(value))`

16. A program includes an Axes variable `ax` representing a visualisation subplot, and a dictionary `data` that contains key-value pairs representing a name and a number associated with that name.

    A programmer wants to display the values at the ends of the bars in a vertical bar chart.

    Given the following for loop code, what's the correct code to display the values at the ends of the bars? `for index, value in enumerate(data.values()):`
    - [ ] (a) `ax.text(str(value),index,str(value))`
    - [x] (b) `ax.text(index,value,str(value))`
    - [ ] (c) `ax.text(index,str(value),value)`
    - [ ] (d) `ax.text(value,index,str(value))`
    - [ ] (e) `ax.text(value,index,value)`

    The correct answers are: `ax.text(index,value,str(value))`, `ax.text(index,str(value),value)`

17. In a box plot, what percentage of the data values are within the box?
    - [ ] (a) 10%
    - [ ] (b) 100%
    - [ ] (c) 25%
    - [ ] (d) 75%
    - [x] (e) 50%

    The correct answer is: 50%

18. The variable `data_dict` contains a dictionary where the keys represent categories and the corresponding values are lists of numbers representing data values in the category. Which of the following is the correct code to display a boxplot of the values with the axes object `ax`?
    - [ ] (a) `ax.boxplot(data_dict)`
    - [ ] (b) `ax.box(data_dict.keys())`
    - [x] (c) `ax.boxplot(data_dict.values())`
    - [ ] (d) `ax.plot(data_dict)`
    - [ ] (e) `ax.box(data_dict)`

    The correct answer is: `ax.boxplot(data_dict.values())`

19. Given a `Figure` object, `fig`, which of the following is the correct code to create an overall title "Some Visualisations" for a figure `fig`?
    - [ ] (a) `fig.title = "Some Visualisations"`
    - [x] (b) `fig.suptitle("Some Visualisations")`
    - [ ] (c) `fig.set_title("Some Visualisations")`
    - [ ] (d) `fig.subtitle("Some Visualisations")`
    - [ ] (e) `fig.title("Some Visualisations")`

    The correct answer is: `fig.suptitle("Some Visualisations")`

20. Given the variables `fig`, `ax` and `filename`, what is the correct code to save the visualisation(s) in a file?
    - [ ] (a) `plt.savefig(filename)`
    - [ ] (b) `ax.savefig(filename)`
    - [ ] (c) `fig.save(filename)`
    - [ ] (d) `ax.save(filename)`
    - [x] (e) `fig.savefig(filename)`

    The correct answer is: `fig.savefig(filename)`

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
