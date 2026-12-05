## Page 1

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 1 of 9
TECHNOLOGICAL UNIVERSITY OF THE SHANNON: MIDLANDS MIDWEST
WINTER EXAMINATIONS 2024/2025
MODULE: 
PROGRAMME(S): 
AL_KSDIM_9JN Master of Science in Software Design with Digitalisation
AL_KCNCM_9 Master of Science in Software Design with Cloud Native 
Computing
AL_KSDIP_9 Postgraduate Diploma in Science in Software Design with 
Digitalisation
AL_KCNCF_9 Master of Science in Software Design with Cloud Native 
Computing
AL_KCYBM_9 Master of Science in Software Design with Cyber Security
AL_KAIMF_9 Master of Science in Software Design with Artificial 
Intelligence
AL_KSAIM_9 Master of Science in Software Design with Artificial 
Intelligence
AL_KSDIF_9 Master of Science in Software Design with Digitalisation
AL_KSDIM_9 Master of Science in Software Design with Digitalisation
AL_KCYBF_9 Master of Science in Software Design with Cyber Security
YEAR OF STUDY: 1
EXAMINER(S): 
Dr. Sean Kennedy (Internal)
Mr. John Barrett (Internal)
Dr. Thiago Rodrigues (Internal)
Dr. Adrielle Nazar Moraes (Internal)
Dr. Nadia Kanwal (External)
TIME ALLOWED: 2 Hours
INSTRUCTIONS: Answer 3 questions. All questions carry equal marks.
MAKE SURE YOU HAVE RECEIVED THE CORRECT EXAM PAPER. PLEASE DO NOT TURN 
OVER THIS PAGE UNTIL YOU ARE INSTRUCTED TO DO SO.
The use of programmable or text storing calculators is expressly forbidden.
SFTW09055-29468 - Object Oriented Programming I

## Page 2

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 2 of 9
Please note that where a candidate answers more than the required number of questions, the 
examiner will mark all questions attempted and then select the highest scoring ones.
There are no additional requirements for this paper.

## Page 3

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 3 of 9
QUESTION 1 [TOTAL MARKS: 25]
Code the UML diagram which is on the next page.
Extra instructions:
 Note that the classes Ape and Cat are in italics in the UML (they are abstract
classes).
 In main() do the following:
o Using an ArrayList typed for WildAnimal, add a Lion whose name is 
“Simba”.
o Using the same ArrayList, add a Gorilla whose name is “Koko”.
o Process the ArrayList in processAnimals().
 In processAnimals() do the following:
o Iterate over the array list.
o Output the details of each wild animal.
o Is the wild animal considered an endangered species? If so, output this 
fact.
Sample Output:
Name is Simba
Name is Koko - is a protected species
Marking Scheme:
 WildAnimal and ProtectedSpecies interfaces [2 marks = 1 mark each]
 Ape class [3 marks]
 Gorilla class [2 marks]
 Chimpanzee class [2 marks]
 Cat class [3 marks]
 Lion class [2 marks]
 Tiger class [2 marks]
 Zoo class [9 marks]
o main() method (4 marks)
o processAnimals(ArrayList) (5 marks)

## Page 4

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 4 of 9
[End of Question 1]

## Page 5

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 5 of 9
QUESTION 2 [TOTAL MARKS: 25]
Code the UML diagram (see page 7). Note: there is nothing to code for the main()
method.
Extra instructions:
\1. Inner classes
a. Code the Laptop class as per the UML diagram.
b. Assume you are writing the following inside the innerClasses() method 
of the Test class:
 Create a Laptop object using its default constructor.
 Invoke the Laptop objects setMemoryCapacity() method passing 
in “4MB”. The reference returned hides all knowledge of the 
inner class used by Laptop (i.e. MemoryImpl) from the client (i.e. 
CodeAssessment2). 
 Output the memory capacity using the getMemoryCapacity() 
method.
\2. Enumerations
a. Code an HouseType enumeration as per the UML diagram.
 This enumeration should contain constants that represent the 
following types of houses (in order): BUNGALOW, 
TWO_STOREY, VILLA, MANSION and CASTLE. 
 Override the toString() to do the following: 
\1. if the house is a BUNGALOW or TWO_STOREY, output 
"The type of house owned by many people."
\2. if the house is a VILLA or MANSION, output "The type of 
house owned by premiership footballers. "
\3. if the house is a CASTLE, output "The type of house 
owned by rock stars."
b. Assume you are writing the following inside the enums() method of the 
Test class:
 declare a MANSION house type and pass it to 
System.out.println();

## Page 6

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 6 of 9
Sample Output:
Output for inner classes:
4MB
Output for enumerations:
The type of house owned by premiership footballers.
Marking Scheme:
 MemoryI interface [1 mark]
 MemoryImpl class [8 marks]
 Laptop class [4 marks]
 innerclasses() method [3 marks]
 HouseType enum [7 marks]
 enums() method [2 marks]

## Page 7

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 7 of 9
[End of Question 2]

## Page 8

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 8 of 9
QUESTION 3 [TOTAL MARKS: 25]
You are given the following program:
(a) [5 Marks]
What is the output from the program?
(b) [10 Marks]
Is the class Seniors properly encapsulated (also known as “advanced 
encapsulation”)? Why or why not? Explain your answer.

## Page 9

SFTW09055-29468 – Object Oriented Programming I
Winter Examinations 2024/2025 Page 9 of 9
(c) [10 Marks]
Use a diagram in support of your answer from (b). This diagram should show the 
situation in the stack and the heap as we execute lines 31/32.
[End of Question 3]
QUESTION 4 [TOTAL MARKS: 25]
Q 4(a) [10 Marks]
Design, in code, a functional interface and a lambda expression that implements it. 
In your answer, explain what a functional interface is.
Q 4(b) [15 Marks]
Compare and contrast, using code examples, method references and lambda 
expressions. In your answer, compare and contrast bound with unbound method 
references.
[End of Question 4]
[END OF EXAM]
