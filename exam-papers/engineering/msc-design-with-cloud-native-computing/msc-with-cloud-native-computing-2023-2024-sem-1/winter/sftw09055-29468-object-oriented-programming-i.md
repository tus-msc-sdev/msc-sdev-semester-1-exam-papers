## Page 1

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2023/2024 Page 1 of 7
TECHNOLOGICAL UNIVERSITY OF THE SHANNON: MIDLANDS MIDWEST
WINTER EXAMINATIONS 2023/2024
MODULE: 
PROGRAMME(S): 
AL_KPGSD_9 Special Purpose Award - Postgraduate Certificate in 
Software Design
AL_KSAIM_9 Master of Science in Software Design with Artificial 
Intelligence
AL_KCNCP_9 Postgraduate Diploma in Science in Software Design with 
Cloud Native Computing
AL_KSVRM_9 Master of Science in Software Design with Augmented 
and Virtual Reality
AL_KCYBM_9 Master of Science in Software Design with Cyber Security
AL_KCNCF_9 Master of Science in Software Design with Cloud Native 
Computing
AL_KSVRP_9 Postgraduate Diploma in Software Design with 
Augmented and Virtual Reality
AL_KCYBR_9 Postgraduate Diploma in Science in Software Design with 
Cyber Security
AL_KSAIP_9 Postgraduate Diploma in Science in Software Design with 
Artificial Intelligence
AL_KCYBF_9 Master of Science in Software Design with Cyber Security
AL_KAIMF_9 Master of Science in Software Design with Artificial 
Intelligence
AL_KCNCM_9 Master of Science in Software Design with Cloud Native 
Computing
YEAR OF STUDY: 1
EXAMINER(S): 
Dr. Sean Kennedy (Internal)
Dr. Thiago Rodrigues (Internal)
Dr. Nadia Kanwal (External)
TIME ALLOWED: 2 Hours
SFTW09055-29468 - Object Oriented Programming I

## Page 2

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2023/2024 Page 2 of 7
INSTRUCTIONS: Answer any 3 questions. All questions carry equal 
marks
MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN 
OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.
The use of programmable or text storing calculators is expressly forbidden.
Please note that where a candidate answers more than the required number of questions, the 
examiner will mark all questions attempted and then select the highest scoring ones.
There are no additional requirements for this paper.

## Page 3

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2023/2024 Page 3 of 7
QUESTION 1 [TOTAL MARKS: 25]
Q 1
Code the UML diagram which is on the next page.
Extra instructions:
 Note that the classes Print and Online are in italics in the UML (they are 
abstract classes).
 In main() do the following:
o Using an ArrayList typed for NewsMedia, add a Tabloid: name is “The 
Irish Daily Star” and its editor is “Des Gibson”.
o Using the same ArrayList, add a SubscriptionService: name is “The 
Huffington Post” and its editor is “Tara Lee”.
o Process the ArrayList in processNewsMedia().
 In processNewsMedia() do the following:
o Iterate over the array list.
o Output the details of each entry.
o Is the entry considered “quality journalism”? If so, output this fact.
Sample Output:
Name is The Irish Daily Star whose editor is Des Gibson
Name is The Huffington Post whose editor is Tara Lee - Quality Journalism
Marking Scheme:
 NewsMedia and QualityJorrnalism interfaces [2 marks = 1 mark each]
 Online class [3 marks]
 Blog class [3 marks]
 SubscriptionService class [3 marks]
 Print class [3 marks]
 Broadsheet class [3 marks]
 Tabloid class [3 marks]
 NewsPortal class [5 marks]
o main() method (2 marks)
o processNewsMedia(ArrayList) (3 marks)

## Page 4

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2023/2024 Page 4 of 7
[End of Question 1]

## Page 5

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2023/2024 Page 5 of 7
QUESTION 2 [TOTAL MARKS: 25]
Q 2
Code the UML diagram which is on the next page.
Extra instructions:
 Planet enum. We are coding only the following planets:
o Venus is 108 million kms from the Sun
o Earth is 149 million kms from the Sun
o Mars is 227 million kms from the Sun
o see Sample Output for what to output from toString()
 MatchStickImpl class:
o Both the class and constructor are private.
o There are no set, get or toString() methods in the class.
o The ingredients for a match stick head are: Potassium, Sulphur and 
Powder.
 No code required for main() in this question.
 In innerClasses() do the following:
o Create a BoxOfMatches (reference and) object.
o Invoke the buyBox() method to get a MatchStick reference (as per
UML).
 The manufacturer is “Maguire&Paterson”.
 The number of matches is 40.
o Using the MatchStick reference, output the match head ingredients to 
the screen. See Sample Output.
 In enums() do the following:
o Iterate over the Planet‘s. For each planet:
 Invoke habitable() to determine if the planet is habitable.
 If the planet is habitable, output the planets details. 
Otherwise, output nothing.
 In habitable() do the following:
o The planet must be > 140 million kms and < 200 million kms from the 
Sun to be considered habitable. Return true or false accordingly.
o See Sample Output. 
Sample Output:
Potassium, Sulphur and Powder - from MatchStickImpl::matchHeadIngredients()
EARTH is 1.49E8 kms from the Sun - output from Planet::toString()

## Page 6

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2023/2024 Page 6 of 7
Marking Scheme:
 MatchStick interface [1 mark]
 BoxOfMatches class [8 marks]
o MatchStickImpl class (6 marks)
o buyBox() method (2 marks)
 Planet enum [8 marks]
o Declaration of constants (3 marks)
o Constructor + methods (5 marks)
 Question2 class [8 marks]
o enums() method (2 marks)
o habitable(Planet) method (3 marks)
o innerClasses() method (3 marks)
o note: no marks for main() method
[End of Question 2]

## Page 7

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2023/2024 Page 7 of 7
QUESTION 3 [TOTAL MARKS: 25]
Q 3(a) [5 Marks]
Compare and contrast mutable and immutable types.
Q 3(b) [20 Marks]
With respect to mutability/immutability, compare and contrast String and 
StringBuilder. Use both diagrams and code to support your answer. 
[End of Question 3]
QUESTION 4 [TOTAL MARKS: 25]
Q 4(a) [10 Marks]
Design, in code, a functional interface and a class that implements it. In your answer, 
explain what a functional interface is.
Q 4(b) [15 Marks]
Using the same functional interface from (a), design an equivalent solution in code 
using a lambda expression implementation. In your answer, define what a lambda 
expression is; and the relationship between lambda expressions and functional 
interfaces. When explaining your code, compare and contrast the lambda 
implementation with the implementation from (a).
[End of Question 4]
[END OF EXAM]
