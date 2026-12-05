# Python basics · CodeRunner

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File     | [![md] Questions][q-link] | [![md] Solution][s-link] | [![moodle]][m-link] |
|----------|---------------------------|--------------------------|---------------------|
| **Copy** | Questions                 |                          |                     |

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

[q-link]: <week-01-python-basics-coderunner-paper.md>
[s-link]: <week-01-python-basics-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928403>

---

### Question 1

Using only string processing features (no loops/lists) design, write and test a Python program which will convert a variable name in snake_case to the equivalent variable name in camelCase.

Specification Table

| Inputs             | Processing Steps                 | Outputs            |
|--------------------|----------------------------------|--------------------|
| name in snake case | Input name in snake case         | name in camel case |
|                    | Replace underscore with space    |                    |
|                    | Capitalise individual "words"    |                    |
|                    | Remove the space                 |                    |
|                    | Change first letter to lowercase |                    |
|                    | Print name in camel case         |                    |

For example:

| Test                 | Input           | Result                                                                                                               |
|----------------------|-----------------|----------------------------------------------------------------------------------------------------------------------|
| Only one underscore  | `variable_name` | Enter the variable name in snake\_case: variable\_name<br>The equivalent variable name in camelCase is: variableName |
| Multiple underscores | `my_var_name`   | Enter the variable name in snake\_case: my\_var\_name<br>The equivalent variable name in camelCase is: myVarName     |
| No underscore        | `variable`      | Enter the variable name in snake\_case: variable<br>The equivalent variable name in camelCase is: variable           |
| Leading underscore   | `_variable`     | Enter the variable name in snake\_case: \_variable<br>The equivalent variable name in camelCase is: variable         |

Answer:(penalty regime: 10, 20, ... %)  

### Question 2

Write a Python program which generates and displays your Superhero name, by adding your favourite colour and the name your favourite animal.

For example:

| Input           | Result                                                                                                                                    |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| black           | Enter the name of your favourite colour: black                                                                                            |
| panther         | Enter the name of your favourite animal: panther                                                                                          |
|                 | Your Superhero Name is: Black Panther                                                                                                     |
| red<br>fox      | Enter the name of your favourite colour: red<br>Enter the name of your favourite animal: fox<br>Your Superhero Name is: Red Fox           |
| grey<br>wolf    | Enter the name of your favourite colour: grey<br>Enter the name of your favourite animal: wolf<br>Your Superhero Name is: Grey Wolf       |
| pink<br>falcon  | Enter the name of your favourite colour: pink<br>Enter the name of your favourite animal: falcon<br>Your Superhero Name is: Pink Falcon   |
| green<br>python | Enter the name of your favourite colour: green<br>Enter the name of your favourite animal: python<br>Your Superhero Name is: Green Python |

Answer:(penalty regime: 10, 20, ... %)

### Question 3

Write and test a program to input a user's fullname (in the format _firstname lastname_) and then generate and display a lowercase username using their firstname and the first initial of their lastname.  
  
Hint: To split the fullname into firstname and lastname using the space between the names, use the code:  
`firstname, lastname = fullname.split()`  
  

This question uses exact matching, so white space matters. 

For example:

| Input          | Result                                                                                             |
|----------------|----------------------------------------------------------------------------------------------------|
| Joe Bloggs     | Enter your first and last names, separated by a space: Joe Bloggs<br>Your username is: joeb        |
| Farouk McNally | Enter your first and last names, separated by a space: Farouk McNally<br>Your username is: faroukm |

Answer:(penalty regime: 10, 20, ... %)

### Question 4

The _Imperial_ System of measurement uses feet and inches to measure short distances.

The following formulae can be used to convert a distance in feet and inches to metres:

total inches = feet × 12 + inches

centimetres = total inches × 2.54

metres = centimetres / 100

Write and test a program which inputs a distance in feet and inches and then calculates and displays the distance in metres, correct to 4 decimal places.

For example:

| Input | Result                                  |
|-------|-----------------------------------------|
| 6     | Enter the number of feet: 6             |
| 5     | Enter the number of inches: 5           |
|       | The distance in metres is 1.9558 metres |
| 29    | Enter the number of feet: 29            |
| 2.5   | Enter the number of inches: 2.5         |
|       | The distance in metres is 8.9027 metres |

Answer:(penalty regime: 10, 20, ... %)

## Question 5

```mermaid
---
config:
  themeVariables:
    xyChart:
      plotColorPalette: "#9BD85A, #FF0000"
---
xychart-beta
    title "Bandwidth (green) vs Throughput (red)"
    x-axis "Time in Seconds" [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    y-axis "Traffic in Bits" 0 --> 110
    bar [100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100]
    line [5, 30, 52, 68, 76, 78, 75, 72, 70, 69, 68, 68, 68, 69, 70]
```

![Network throughput](images/a9db41ed29-network-throughput.png)

Network throughput is the average rate of successful message delivery over a communication channel. Maximum achievable throughput for a single TCP connection is determined by different factors.

In the case of light to moderate packet loss when the TCP rate is limited by the congestion avoidance algorithm, the throughput limit can be calculated according to the formula

$\mathit{limit} = \frac{MSS}{RTT \sqrt{P_{loss}}}$

where _MSS_ is the maximum segment size (an integer value), _RTT_ is the round-trip time and _P_<sub>_loss_</sub> is the probability of packet loss.

Write a program which calculates and displays the throughput limit based on the maximum segment size (MSS), the round-trip time _RTT_ and the probability of packet loss. The result should be displayed to 2 decimal places.

For example:

| Input                    | Result                                                                                                                                           |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| 1024<br>0.05<br>0.01     | Enter the maximum segment size: 1024<br>Enter the round-trip time: 0.05<br>Enter the probability of packet loss: 0.01<br>Limit is 204800.00      |
| 1460<br>0.03729<br>0.001 | Enter the maximum segment size: 1460<br>Enter the round-trip time: 0.03729<br>Enter the probability of packet loss: 0.001<br>Limit is 1238113.54 |
| 536<br>0.00742<br>0.005  | Enter the maximum segment size: 536<br>Enter the round-trip time: 0.00742<br>Enter the probability of packet loss: 0.005<br>Limit is 1021588.23  |

Answer:(penalty regime: 10, 20, ... %)

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
