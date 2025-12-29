# Python Course

Created: October 28, 2025 10:53 AM
Updated: December 29, 2025 4:15 PM
Description: The document covers Python programming fundamentals, including input/output operations, conditional statements, loops, functions, and data structures like lists, tuples, and dictionaries. Key concepts include the use of comparison operators, handling exceptions, and the importance of testing and debugging code. It also introduces recursion, logical and bitwise operations, and provides examples of common programming tasks, such as creating a Tic Tac Toe game and calculating factorials.

PCEP™ – Certified Entry-Level Python Programmer

print(”My”,”name”,“is”,sep=”_”,end=”*”)

print(”Bhanu”,”pradeep”,sep=”*”,end=”\n”)

output :  `My_name_is*Bhanu*pradeep` 

print keyword  arguments **sep** and **end**

 a string may be multiplied by using the following trick: `"string" * 2` will produce `"stringstring"`

# **Key takeaways**

1. The `print()` function is a **built-in** function. It prints/outputs a specified message to the screen/console window.

2. Built-in functions, contrary to user-defined functions, are always available and don't have to be imported. Python 3.8 comes with 69 built-in functions. You can find their full list provided in alphabetical order in the [Python Standard Library](https://docs.python.org/3/library/functions.html).

3. To call a function (this process is known as **function invocation** or **function call**), you need to use the function name followed by parentheses. You can pass arguments into a function by placing them inside the parentheses. You must separate arguments with a comma, e.g., `print("Hello,", "world!")`. An "empty" `print()` function outputs an empty line to the screen.

4. Python strings are delimited with **quotes**, e.g., `"I am a string"` (double quotes), or `'I am a string, too'` (single quotes).

5. Computer programs are collections of **instructions**. An instruction is a command to perform a specific task when executed, e.g., to print a certain message to the screen.

6. In Python strings the **backslash** (`\`) is a special character which announces that the next character has a different meaning, e.g., `\n` (the **newline character**) starts a new output line.

7. **Positional arguments** are the ones whose meaning is dictated by their position, e.g., the second argument is outputted after the first, the third is outputted after the second, etc.

8. **Keyword arguments** are the ones whose meaning is not dictated by their location, but by a special word (keyword) used to identify them.

9. The `end` and `sep` parameters can be used for formatting the output of the `print()` function. The `sep` parameter specifies the separator between the outputted arguments, e.g., `print("H", "E", "L", "L", "O", sep="-")`, whereas the `end` parameter specifies what to print at the end of the print statement.

 

## 🔢 Decimal → Octal Conversion (Base-10 to Base-8)

Octal uses **base 8**, so the digits are:

**0 1 2 3 4 5 6 7**

### 🔁 Method: Repeated Division by 8

1. Divide the decimal number by **8**
2. Write down the **remainder**
3. Divide the **quotient** again by 8
4. Repeat until the quotient becomes **0**
5. Read the remainders **from bottom to top**

### ✅ Example: Convert **125 (decimal)** to **octal**

| Division | Quotient | Remainder |
| --- | --- | --- |
| 125 ÷ 8 | 15 | 5 |
| 15 ÷ 8 | 1 | 7 |
| 1 ÷ 8 | 0 | 1 |

👉 Read remainders **bottom → top**

**125₁₀ = 175₈**

If an integer number is preceded by an `0O` or `0o` prefix (zero-o), it will be treated as an octal value. This means that the number must contain digits taken from the [0..7] range only.
`0o123` is an **octal** number with a (decimal) value equal to `83`.
The second convention allows us to use **hexadecimal** numbers. Such numbers should be preceded by the prefix `0x` or `0X` (zero-x).

## 🔢 Decimal → Hexadecimal (Base-10 to Base-16)

Hexadecimal uses **base 16**, digits are:

**0–9, A(10), B(11), C(12), D(13), E(14), F(15)**

### 🔁 Method: Repeated Division by 16

Steps are **exactly the same**, only the divisor changes.

---

### ✅ Example: Convert **125 (decimal)** to **hex**

| Division | Quotient | Remainder |
| --- | --- | --- |
| 125 ÷ 16 | 7 | 13 → D |
| 7 ÷ 16 | 0 | 7 |

👉 Read remainders **bottom → top**

**125₁₀ = 7D₁₆**

## Binary → Octal (Groups of 3 bits)

Each **3 binary bits** directly map to **one octal digit**.

### Binary to Octal Table

```
000 → 0     001 → 1     010 → 2     011 → 3
100 → 4     101 → 5     110 → 6     111 → 7

```

### ✅ Example

Convert **101101₂** to octal

1. Group from **right to left** in 3s:

```
101 101

```

1. Convert each group:

```
101 → 5
101 → 5

```

👉 **101101₂ = 55₈**

✔ No division needed

✔ Very fast for exams

---

## 🔹 Binary → Hexadecimal (Groups of 4 bits)

Each **4 binary bits** map to **one hex digit**.

### Binary to Hex Table

```
0000→00001→10010→20011→3
0100→40101→50110→60111→7
1000→81001→91010→A1011→B
1100→C1101→D1110→E1111→F

```

### ✅ Example

Convert **101101₂** to hex

1. Group from **right to left** in 4s:

```
00101101

```

1. Convert:

```
0010→2
1101→D

```

👉 **101101₂ = 2D₁₆**

---

## 🎯 Memory Shortcut (One-Line Rule)

> Binary → Octal → group 3 bits
> 
> 
> **Binary → Hex → group 4 bits**
> 

---

## 🔁 How This Helps with Decimal

To convert **Decimal → Octal / Hex quickly**:

1. Convert **decimal → binary**
    
    

`0x123` is a **hexadecimal** number with a (decimal) value equal to `291`. The print() function can manage these values too. Try this:

The letter `E` (you can also use the lower-case letter `e` - it comes from the word **exponent**) is a concise record of the phrase *times ten to the power of*.

`3E8`  means `3 x 108`.

Note:

- the **exponent** (the value after the *E*) has to be an integer;
- the **base** (the value in front of the *E*) may be an integer.

Python always chooses **the more economical form of the number's presentation**, and you should take this into consideration when creating literals.

print(0.0000000000000000000001)

this is the result:

```
1e-22
```

These two Boolean values have strict denotations in Python:

```
True
False
```

You cannot change anything - you have to take these symbols as they are, including **case-sensitivity**.

# **Key takeaways**

1. **Literals** are notations for representing some fixed values in code. Python has various types of literals - for example, a literal can be a number (numeric literals, e.g., `123`), or a string (string literals, e.g., "I am a literal.").

2. The **binary system** is a system of numbers that employs *2* as the base. Therefore, a binary number is made up of 0s and 1s only, e.g., `1010` is *10* in decimal.

Octal and hexadecimal numeration systems, similarly, employ

*8*

and

*16*

as their bases respectively. The hexadecimal system uses the decimal numbers and six extra letters.

3. **Integers** (or simply **int**s) are one of the numerical types supported by Python. They are numbers written without a fractional component, e.g., `256`, or `-1` (negative integers).

4. **Floating-point** numbers (or simply **float**s) are another one of the numerical types supported by Python. They are numbers that contain (or are able to contain) a fractional component, e.g., `1.27`.

5. To encode an apostrophe or a quote inside a string you can either use the escape character, e.g., `'I\'m happy.'`, or open and close the string using an opposite set of symbols to the ones you wish to encode, e.g., `"I'm happy."` to encode an apostrophe, and `'He said "Python", not "typhoon"'` to encode a (double) quote.

6. **Boolean values** are the two constant objects `True` and `False` used to represent truth values (in numeric contexts `1` is `True`, while `0` is `False`.

**EXTRA**

There is one more, special literal that is used in Python: the `None` literal. This literal is a so-called `NoneType` object, and it is used to represent **the absence of a value**. We'll tell you more about it soon.

We'll begin with the operators which are associated with the most widely recognizable arithmetic operations:

`+`, `-`, `*`, `/`, `//`, `%`, `**`

Data and operators when connected together form **expressions**. The simplest expression is a literal itself.

**Remember**: It's possible to formulate the following rules based on this result:

- when **both** `*` arguments are integers, the result is an integer, too;
- when **at least one** `*` argument is a float, the result is a float, too.

This is an important distinction to remember.

print(2 ** 4)
print(2 ** 3.)
print(2. ** 3)
print(2. ** 3.)

```
16
8.0
8.0
8.0
```

```
print(6 // 4)

print(6. // 4)

```

/ —> always float

// → Integer By Integer gives Integer.

Imagine that we used `/` instead of `//` - could you predict the results?

Yes, it would be `1.5` in both cases. That's clear.

But what results should we expect with `//` division?

Run the code and see for yourself.

What we get is two ones - one integer and one float.

The result of integer division is always rounded to the nearest integer value that is less than the real (not rounded) result.

```
print(-6 // 4)
print(6. // -4)
```

Note: some of the values are negative. This will obviously affect the result. But how?

The result is two negative twos. The real (not rounded) result is `-1.5` in both cases. However, the results are the subjects of rounding. The **rounding goes toward the lesser integer value**, and the lesser integer value is `-2`, hence: `-2` and `-2.0`.

```
print(14 % 4)

```

As you can see, the result is two. This is why:

- `14 // 4` gives `3` → this is the integer **quotient**;
- `3 * 4` gives `12` → as a result of **quotient and divisor multiplication**;
- `14 - 12` gives `2` → this is the **remainder**.

```
print(12 % 4.5)

```

 The formula for the modulo a(modb)a space open paren mod b close paren𝑎(mod𝑏) is given by a−b×⌊a/b⌋a minus b cross the floor of a / b end-floor𝑎−𝑏×⌊𝑎/𝑏⌋, where ⌊a/b⌋the floor of a / b end-floor⌊𝑎/𝑏⌋ is the floor of the quotient (the largest integer less than or equal to the quotient). 

What is the result?

Check

`3.0` - not `3` but `3.0` (the rule still works: `12 // 4.5` gives `2.0`; `2.0 * 4.5` gives `9.0`; `12 - 9.0` gives `3.0`)

```
print(9 % 6 % 2)
```

- from left to right: first `9 % 6` gives `3`, and then `3 % 2` gives `1`;

The result should be `1`. This operator has **left-sided binding**. 

# **Operators and their bindings: exponentiation**

Repeat the experiment, but now with exponentiation.

Use this snippet of code:

```
print(2 ** 2 ** 3)

```

The two possible results are:

- `2 ** 2` → `4`; `4 ** 3` → `64`
- `2 ** 3` → `8`; `2 ** 8` → `256`  —> Answer

Run the code. What do you see?

The result clearly shows that **the exponentiation operator uses right-sided binding**.

| Priority | Operator |  |
| --- | --- | --- |
| 1 | `**` |  |
| 2 | `+`, `-` (note: unary operators located next to the right of the power operator bind more strongly) | unary |
| 3 | `*`, `/`, `//`, `%` |  |
| 4 | `+`, `-` | binary |

# **Key takeaways**

1. An **expression** is a combination of values (or variables, operators, calls to functions ‒ you will learn about them soon) which evaluates to a certain value, e.g., `1 + 2`.

2. **Operators** are special symbols or keywords which are able to operate on the values and perform (mathematical) operations, e.g., the `*` operator multiplies two values: `x * y`.

3. Arithmetic operators in Python: `+` (addition), `-` (subtraction), `*` (multiplication), `/` (classic division ‒ always returns a float), `%` (modulus ‒ divides left operand by right operand and returns the remainder of the operation, e.g., `5 % 2 = 1`), `**` (exponentiation ‒ left operand raised to the power of right operand, e.g., `2 ** 3 = 2 * 2 * 2 = 8`), `//` (floor/integer division ‒ returns a number resulting from division, but rounded down to the nearest whole number, e.g., `3 // 2.0 = 1.0`)

4. A **unary** operator is an operator with only one operand, e.g., `-1`, or `+3`.

5. A **binary** operator is an operator with two operands, e.g., `4 + 5`, or `12 % 5`.

6. Some operators act before others – **the hierarchy of priorities**:

- the `*` operator (exponentiation) has the highest priority;
- then the unary `+` and  (note: a unary operator to the right of the exponentiation operator binds more strongly, for example: `4 ** -1` equals `0.25`)
- then , `/`, `//`, and `%`;
- and, finally, the lowest priority: the binary `+` and .

7. Subexpressions in **parentheses** are always calculated first, e.g., `15 - 1 * (5 * (1 + 2)) = 0`.

8. The **exponentiation** operator uses **right-sided binding**, e.g., `2 ** 2 ** 3 = 256`.

print((-2 / 4), (2 / 4), (2 // 4), (-2 // 4))
`-0.5 0.5 0 -1`

(2 % -4)

a= qn+ r 

quotient is calculated with floor $q = \left\lfloor \frac{2}{-4} \right\rfloor = \lfloor -0.5 \rfloor = -1$

$2 = (-1)(-4) + r$

$2 = 4 + r$

r = -2

**What are variables?**

What does every Python variable have?

- a name;
- a value (the content of the container)
- upper- and lower-case letters are treated as different (a little differently than in the real world - *Alice* and *ALICE* are the same first names, but in Python they are two different variable names, and consequently, two different variables);
- the name of the variable must not be any of Python's reserved words
    
    [https://peps.python.org/pep-0008/](https://peps.python.org/pep-0008/)
    

recommends the following naming convention for variables and functions in Python:

- variable names should be lowercase, with words separated by underscores to improve readability (e.g., `var`, `my_variable`)
- function names follow the same convention as variable names (e.g., `fun`, `my_function`)
- it's also possible to use mixed case (e.g., `myVariable`), but only in contexts where that's already the prevailing style, to retain backwards compatibility with the adopted convention.

Reserved keywords

`['False', 'None', 'True', 'and', 'as', 'assert', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']`

**Shortcut operators**

```
x = x * 2
```

You may use an expression like this if you can't fall asleep and you're trying to deal with it using some good, old-fashioned methods:

```
sheep = sheep + 1
```

Python offers you a shortened way of writing operations like these, which can be coded as follows:

```
x*= 2
sheep+= 1
```

If `op` is a two-argument operator (this is a very important condition) and the operator is used in the following context:

```
variable = variableop expression
```

It can be simplified and shown as follows:

```
variable op= expression
```

Take a look at the examples below. Make sure you understand them all.

`i = i + 2 * j` ⇒ `i += 2 * j`

`var = var / 2` ⇒ `var /= 2`

`rem = rem % 10` ⇒ `rem %= 10`

`j = j - (i + var + rem)` ⇒ `j -= (i + var + rem)`

`x = x ** 2` ⇒ `x **= 2`

kilometers = 12.25
miles = 7.38

miles_to_kilometers = miles * 1.61
kilometers_to_miles = kilometers / 1.61

print(miles, "miles is", round(miles_to_kilometers, 2), "kilometers")
print(kilometers, "kilometers is", round(kilometers_to_miles, 2), "miles")

```
7.38 miles is 11.88 kilometers
12.25 kilometers is 7.61 miles
```

# **The input() function**

We're now going to introduce you to a completely new function, which seems to be a mirror reflection of the good old `print()` function.

Well, `print()` sends data to the console.

The new function gets data from it.

`print()` has no usable result. The meaning of the new function is to **return a very +usable result**.

The function is named `input()`. The name of the function says everything.

The `input()` function is able to read data entered by the user and to return the same data to the running program.

anything = input("Tell me anything\n")
print("Hmm...", anything, "... Really?")

# **The result of the input() function**

We've said it already, but it must be unambiguously stated once again: the **result of the `input()` function is a string**.

A string containing all the characters the user enters from the keyboard. It is not an integer or a float.

The last line of the sentence explains everything - you tried to apply the `**` operator to `'str'` (string) accompanied with `'float'`.

This is prohibited.

This should be obvious - can you predict the value of `"to be or not to be"` raised to the power of `2`?

We can't. Python can't either.

Have we fallen into a deadlock? Is there a solution to this issue? Of course there is.

# **Type casting**

Python offers two simple functions to specify a type of data and solve this problem - here they are: `int()` and `float()`.

# **Concatenation**

The `+` (plus) sign, when applied to two strings, becomes a **concatenation operator**:

```
string + string
```

It replicates the string the same number of times specified by the number.

For example:

- `"James" * 3` gives `"JamesJamesJames"`
- `3 * "an"` gives `"ananan"`
- `5 * "2"` (or `"2" * 5`) gives `"22222"` (not `10`!)

You already know how to use the `int()` and `float()` functions to convert a string into a number.

This type of conversion is not a one-way street. You can also **convert a number into a string**, which is way easier and safer ‒ this kind of operation is always possible.

A function capable of doing that is called `str()`

Need to practice : TODO

hour = int(input("Starting time (hours): ")) 
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))

total_minutes = hour*60 + mins + dura
end_time = (total_minutes//60)%24
end_minutes = total_minutes %  60

print("End_time Hours : Minutes ",end_time ," : ",end_minutes)

Sample input:`12
17
59`

Expected output: `13:16`

# **Python Essentials 1:Module 3**

**Boolean Values, Conditional Execution, Loops, Lists and List Processing, Logical and Bitwise Operations**

## **Comparison: equality operator**

Question: **are two values equal**?

To ask this question, you use the `==` (equal equal) operator.

Don't forget this important distinction:

- `=` is an **assignment operator**, e.g., `a = b` assigns `a` with the value of `b`;
- `==` is the question *are these values equal?*; `a == b` **compares** `a` and `b`.

It is a **binary operator with left-sided binding**. It needs two arguments and **checks if they are equal**.

: What is the result of the following comparison?

`2 == 2.`    Check

This question is not as easy as the first one. Luckily, Python is able to convert the integer value into its real equivalent, and consequently, the answer is `True`.

## **Inequality: the *not equal to* operator (!=)**

The `!=` (not equal to) operator compares the values of two operands, too. Here is the difference: if they are equal, the result of the comparison is `False`. If they are not equal, the result of the comparison is `True`.

## **Comparison operators: greater than or equal to**

The *greater than* operator has another special, **non-strict** variant, but it's denoted differently than in classical arithmetic notation: `>=` (greater than or equal to).

| Priority | Operator |  |
| --- | --- | --- |
| 1 | `+`, `-` | unary |
| 2 | `**` |  |
| 3 | `*`, `/`, `//`, `%` |  |
| 4 | `+`, `-` | binary |
| 5 | `<`, `<=`, `>`, `>=` |  |
| 6 | `==`, `!=` |  |

# **Conditions and conditional execution**

You already know how to ask Python questions, but you still don't know how to make reasonable use of the answers. You have to have a mechanism which will allow you to do something **if a condition is met, and not do it if it isn't**.

It's just like in real life: you do certain things or you don't when a specific condition is met or not, e.g., you go for a walk if the weather is good, or stay home if it's wet and cold.

To make such decisions, Python offers a special instruction. Due to its nature and its application, it's called a **conditional instruction** (or conditional statement).

This conditional statement consists of the following, strictly necessary, elements in this and this order only:

- the `if` keyword;
- one or more white spaces;
- an expression (a question or an answer) whose value will be interpreted solely in terms of `True` (when its value is non-zero) and `False` (when it is equal to zero);
- a **colon** followed by a newline;
- an **indented** instruction or set of instructions (at least one instruction is absolutely required); the **indentation** may be achieved in two ways - by inserting a particular number of spaces (the recommendation is to use **four spaces of indentation**), or by using the *tab* character; note: if there is more than one instruction in the indented part, the indentation should be the same in all lines; even though it may look the same if you use tabs mixed with spaces, it's important to make all indentations **exactly the same** - Python 3 **does not allow mixing spaces and tabs** for indentation.

Thus, there is a new word: `else` - this is a **keyword**.

The part of the code which begins with `else` says what to do if the condition specified for the `if` is not met (note the **colon** after the word).

The *if-else* execution goes as follows:

- if the condition evaluates to **True** (its value is not equal to zero), the `perform_if_condition_true` statement is executed, and the conditional statement comes to an end;
- if the condition evaluates to **False** (it is equal to zero), the `perform_if_condition_false` statement is executed, and the conditional statement comes to an end.

```
if the_weather_is_good:
    go_for_a_walk()
elif tickets_are_available:
    go_to_the_theater()
elif table_is_available:
    go_for_lunch()
else:
    play_chess_at_home()

```

The way to assemble subsequent *if-elif-else* statements is sometimes called a **cascade**.

- ou **mustn't use `else` without a preceding `if`**;
- `else` is always the **last branch of the cascade**, regardless of whether you've used `elif` or not;
- `else` is an **optional** part of the cascade, and may be omitted;
- if there is an else branch in the cascade, only one of all the branches is executed;
- if there is no else branch, it's possible that none of the available branches is executed.

In this case, we'll use a kind of notation which is not an actual programming language (it can be neither compiled nor executed), but it is formalized, concise and readable. It's called **pseudocode**.

Python often comes with a lot of built-in functions that will do the work for you. For example, to find the largest number of all, you can use a Python built-in function called `max()`

# Read three numbers.

number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
number3 = int(input("Enter the third number: "))

# Check which one of the numbers is the greatest

# and pass it to the largest_number variable.

largest_number = max(number1, number2, number3)

# Print the result.

print("The largest number is:", largest_number)

By the same fashion, you can use the `min()` function to return the lowest number. 

income = float(input("Enter the annual income: "))

if income < 85528 :
tax = (income * 18/100) - 556.2
if tax < 0 :
tax = 0.0
else:
tax = (((income - 85528)*(32/100)) +  14839.2)

tax = round(tax, 0)
print("The tax is:", tax, "thalers")

```
Enter the annual income: 1000
```

```
The tax is: 0.0 thalers

```

```
Enter the annual income: 10000
```

```
The tax is: 1244.0 thalers

```

```
Enter the annual income: 100000
```

```
The tax is: 19470.0 thalers

```

```
Enter the annual income: -100
```

```
The tax is: 0.0 thalers
```

year = int(input("Enter a year: "))

if year < 1582:
print("Not within the Gregorian calendar period")

elif (year % 4 !=0) :
print("Common year")

elif year % 100 != 0:
print("Leap year")

elif year % 400 != 0 :
print("Common year")

else :
print("Else : Leap year")

```
Enter a year: 2015
```

```
Common year

```

```
Enter a year: 1999
```

```
Common year

```

```
Enter a year: 1996
```

```
Leap year

```

```
Enter a year: 1580
```

```
Not within the Gregorian calendar period
```

# **Key takeaways**

1. The **comparison** (otherwise known as *relational*) operators are used to compare values. The table below illustrates how the comparison operators work, assuming that `x = 0`, `y = 1`, and `z = 0`:

| Operator | Description | Example |
| --- | --- | --- |
| `==` | returns `True` if operands' values are equal, and `False` otherwise |  |
| `!=` | returns `True` if operands' values are not equal, and `False` otherwise | `x != y  # True
x != z  # False` |
| `>` | `True` if the left operand's value is greater than the right operand's value, and `False` otherwise | `x > y  # False
y > z  # True` |
| `<` | `True` if the left operand's value is less than the right operand's value, and `False` otherwise | `x < y  # True
y < z  # False` |
| `≥` | `True` if the left operand's value is greater than or equal to the right operand's value, and `False` otherwise | `x >= y  # False
x >= z  # True
y >= z  # True` |
| `≤` | `True` if the left operand's value is less than or equal to the right operand's value, and `False` otherwise | `x <= y  # True
x <= z  # True
y <= z  # False` |

x = 1
y = 1.0
z = "1"

if x == y:
print("one")
if y == int(z):
print("two")
elif x == y:
print("three")
else:
print("four")

- `x == y` → `1 == 1.0`
- In Python, **int and float are compared by value**
- `1 == 1.0` → ✅ **True**

*** 

one
two

**while**

The semantic difference is more important: when the condition is met, *if* performs its statements **only once**; *while* **repeats the execution as long as the condition evaluates to `True`**.

while conditional_expression:
instruction_one
instruction_two
instruction_three
:
:
instruction_n

• the body should be able to change the condition's value, because if the condition is `True` at the beginning, the body might run continuously to infinity - notice that doing a thing usually decreases the number of things to do).

## **An infinite loop**

An infinite loop, also called an **endless loop**, is a sequence of instructions in a program which repeat indefinitely (loop endlessly.)

Here's an example of a loop that is not able to finish its execution:

```
while True:

    print("I'm stuck inside a loop.")

```

If you want to get the best learning experience from seeing how an infinite loop behaves, launch IDLE, create a New File, copy-paste the above code, save your file, and run the program. What you will see is the never-ending sequence of `"I'm stuck inside a loop."` strings printed to the Python console window. To terminate your program, just press *Ctrl-C* (or *Ctrl-Break* on some computers). This will cause the so-called `KeyboardInterrupt` exception and let your program get out of the loop. We'll talk about it later in the course.

Secret_number

user_input = int(input("Enter the secret Integer Number :"))

while user_input != secret_number:
print("Ha ha! You're stuck in my loop!")
user_input = int(input("Enter the secret Integer Number :"))

print(f"Secret Number :{secret_number}")
print("Well done, muggle! You are free now.")

```
+================================+
| Welcome to my game, muggle!    |
| Enter an integer number        |
| and guess what number I've     |
| picked for you.                |
| So, what is the secret number? |
+================================+

Enter the secret Integer Number :777
```

```
Secret Number :777
Well done, muggle! You are free now.
```

# **Looping your code with for**

Another kind of loop available in Python comes from the observation that sometimes it's more important to **count the "turns" of the loop** than to check the conditions.

Imagine that a loop's body needs to be executed exactly one hundred times. If you would like to use the `while` loop to do it, it may look like this:

```
i = 0

while i < 100:

    # do_something()

    i += 1

```

It would be nice if somebody could do this boring counting for you. Is that possible?

Of course it is - there's a special loop for these kinds of tasks, and it is named `for`.

Actually, the `for` loop is designed to do more complicated tasks - **it can "browse" large collections of data item by item**. We'll show you how to do that soon, but right now we're going to present a simpler variant of its application.

for i in range(100):
    # do_something()
    pass

There are some new elements. Let us tell you about them:

- the *for* keyword opens the `for` loop; note - there's no condition after it; you don't have to think about conditions, as they're checked internally, without any intervention;
- any variable after the *for* keyword is the **control variable** of the loop; it counts the loop's turns, and does it automatically;
- the *in* keyword introduces a syntax element describing the range of possible values being assigned to the control variable;
- the `range()` function (this is a very special function) is responsible for generating all the desired values of the control variable; in our example, the function will create (we can even say that it will **feed** the loop with) subsequent values from the following set: 0, 1, 2 .. 97, 98, 99; note: in this case, the `range()` function starts its job from 0 and finishes it one step (one integer number) before the value of its argument;
- note the *pass* keyword inside the loop body - it does nothing at all; it's an **empty instruction** - we put it here because the `for` loop's syntax demands at least one instruction inside the body (by the way - `if`, `elif`, `else` and `while` express the same thing)

range(100) —> starts from 0 -99

range(2-8) —> starts from 2 ends with 7

range(2,100,2) —> starts from 2 ends with 98 increment by 2

Note: if the set generated by the `range()` function is empty, the loop won't execute its body at all.

Just like here - there will be no output:

```
for i in range(1, 1):

    print("The value of i is currently", i)

```

Note: the set generated by the `range()` has to be sorted in **ascending order**. There's no way to force the `range()` to create a set in a different form when the `range()` function accepts exactly two arguments. This means that the `range()`'s second argument must be greater than the first.

# Write a for loop that counts to five.

```
# Body of the loop - print the loop iteration number and the word "Mississippi".
# Body of the loop - use: time.sleep(1)

```

# Write a print function with the final message.

import time

for count in range(5):
print(f"{count+1} Mississippi")
time.sleep(1)
print("Ready or not, here I come!")

```
1 Mississippi
1 Mississippi
2 Mississippi
3 Mississippi
4 Mississippi
5 Mississippi
Ready or not, here I come!

```

**The break and continue statements**

secret_word = "chupacabra"

while True:
user_input = input("Enter the Secret word :")
if user_input == secret_word:
break

print("You've successfully left the loop.")

```
Enter the Secret word :bhanu
Enter the Secret word :bhanu
Enter the Secret word :pradeep
Enter the Secret word :chupacabra
You've successfully left the loop.
```

• Ugly Vowel Eater

vowels = ["A","E","I","O","U"]
user_word = input("Enter a word :")
user_word = user_word.upper()

for letter in user_word:
if letter in vowels:
continue
print(letter)

```
Enter a word :bhanu
B
H
N
```

• Pretty Vowel Eater
• 

```bash
word_without_vowels = ""
vowels = ["A","E","I","O","U"]

user_word = input("Enter a word :")
user_word = user_word.upper()

for letter in user_word:
    if letter in vowels:
        continue
    else:
        word_without_vowels += letter
        
print(word_without_vowels)
```

```bash
Enter a word :Gregory
GRGRY
Enter a word :abstemious
BSTMS
Enter a word :IQUEA
Q
```

**The while loop and the else branch**

As you may have suspected, **loops may have the `else` branch too, like `if`s**.

The loop's `else` branch is **always executed once, regardless of whether the loop has entered its body or no**

 **fully completed layers**

```bash
blocks = int(input("Enter the number of blocks: "))

height = 0
layer = 1

while blocks>=layer:
    blocks-=layer
    height+=1
    layer+=1
    

print("The height of the pyramid:", height)

```

```
Enter the number of blocks: 0
The height of the pyramid: 0
Enter the number of blocks: 6
The height of the pyramid: 3
Enter the number of blocks: 20
The height of the pyramid: 5
Enter the number of blocks: 1000
The height of the pyramid: 44
Enter the number of blocks: 2
The height of the pyramid: 1

```

```bash
**Collatz's hypothesis**

c0 = int(input("Enter a Non Negative Integer Number : "))
steps = 0

while c0 != 1:
    steps+=1
    if c0 % 2 == 1 :
        c0 = (3*c0+1)
        print(c0)
    else:
        c0 = c0//2
        print(c0)
        
print("steps :",steps)
```

# **Key takeaways**

1. There are two types of loops in Python: `while` and `for`:

- the `while` loop executes a statement or a set of statements as long as a specified boolean condition is true, e.g.:

```
# Example 1

while True:

    print("Stuck in an infinite loop.")

# Example 2

counter = 5

while counter > 2:

    print(counter)

    counter -= 1

```

- the `for` loop executes a set of statements many times; it's used to iterate over a sequence (e.g., a list, a dictionary, a tuple, or a set - you will learn about them soon) or other objects that are iterable (e.g., strings). You can use the `for` loop to iterate over a sequence of numbers using the built-in `range` function. Look at the examples below:

```
# Example 1

word = "Python"

for letter in word:

    print(letter, end="*")

# Example 2

for i in range(1, 10):

    if i % 2 == 0:

        print(i)

```

2. You can use the `break` and `continue` statements to change the flow of a loop:

- You use `break` to exit a loop, e.g.:

```
text = "OpenEDG Python Institute"

for letter in text:

    if letter == "P":

        break

    print(letter, end="")

```

- You use `continue` to skip the current iteration, and continue with the next iteration, e.g.:

```
text = "pyxpyxpyx"

for letter in text:

    if letter == "x":

        continue

    print(letter, end="")

```

3. The `while` and `for` loops can also have an `else` clause in Python. The `else` clause executes after the loop finishes its execution as long as it has not been terminated by `break`, e.g.:

```
n = 0

while n != 3:

    print(n)

    n += 1

else:

    print(n, "else")

print()

for i in range(0, 3):

    print(i)

else:

    print(i, "else")

```

4. The `range()` function generates a sequence of numbers. It accepts integers and returns range objects. The syntax of `range()` looks as follows: `range(start, stop, step)`, where:

- `start` is an optional parameter specifying the starting number of the sequence ( by default)
    
    0
    
- `stop` is an optional parameter specifying the end of the sequence generated (it is not included),
- and `step` is an optional parameter specifying the difference between the numbers in the sequence ( by default.)
    
    1
    

Example code:

```
for i in range(3):

    print(i, end=" ")  # Outputs: 0 1 2

for i in range(6, 1, -2):

    print(i, end=" ")  # Outputs: 6, 4, 2

```

 

# **Key takeaways: continued**

**Exercise 1**

Create a `for` loop that counts from 0 to 10, and prints odd numbers to the screen. Use the skeleton below:

```
for i in range(1, 11):
    # Line of code.
        # Line of code.

```

**Exercise 2**

Create a `while` loop that counts from 0 to 10, and prints odd numbers to the screen. Use the skeleton below:

```
x = 1
while x < 11:
    # Line of code.
        # Line of code.
    # Line of code.

```

**Exercise 3**

Create a program with a `for` loop and a `break` statement. The program should iterate over characters in an email address, exit the loop when it reaches the `@` symbol, and print the part before `@` on one line. Use the skeleton below:

```
for ch in "john.smith@pythoninstitute.org":
    if ch == "@":
        # Line of code.
    # Line of code.

```

**Exercise 4**

Create a program with a `for` loop and a `continue` statement. The program should iterate over a string of digits, replace each `0` with `x`, and print the modified string to the screen. Use the skeleton below:

```
for digit in "0165031806510":
    if digit == "0":
        # Line of code.
        # Line of code.
    # Line of code.

```

**Exercise 5**

What is the output of the following code?

```
n = 3

while n > 0:
    print(n + 1)
    n -= 1
else:
    print(n)

```

**Exercise 6**

What is the output of the following code?

```
n = range(4)

for num in n:
    print(num - 1)
else:
    print(num)

```

**Exercise 7**

What is the output of the following code?

```
for i in range(0, 6, 3):
    print(i)

```

## Logic and bit operations in Python | and, or, not

It's clear that Python must have operators to build conjunctions and disjunctions. Without them, the expressive power of the language would be substantially weakened. They're called **logical operators**. **and**

One logical conjunction operator in Python is the word *and*. It's a **binary operator with a priority that is lower than the one expressed by the comparison operators**. It allows us to code complex conditions without the use of parentheses like this one:

counter > 0 and value == 100
If we consider the conjunction of `A and B`, the set of possible values of arguments and corresponding values of the conjunction looks as follows:

| Argument `A` | Argument `B` | `A and B` |
| --- | --- | --- |
| `False` | `False` | `False` |
| `False` | `True` | `False` |
| `True` | `False` | `False` |
| `True` | `True` | `True` |

## **or**

A disjunction operator is the word `or`. It's a **binary operator with a lower priority than `and`** (just like `+` compared to `*`). Its truth table is as follows:

| Argument `A` | Argument `B` | `A or B` |
| --- | --- | --- |
| `False` | `False` | `False` |
| `False` | `True` | `True` |
| `True` | `False` | `True` |
| `True` | `True` | `True` |

In addition, there's another operator that can be applied for constructing conditions. It's a **unary operator performing a logical negation**. Its operation is simple: it turns truth into falsehood and falsehood into truth.

This operator is written as the word `not`, and its **priority is very high: the same as the unary `+` and `-`**. Its truth table is simple:

| Argument | `not` Argument |
| --- | --- |
| `False` | `True` |
| `True` | `False` |

## **Logical values vs. single bits**

Logical operators take their arguments as a whole regardless of how many bits they contain. The operators are aware only of the value: zero (when all the bits are reset) means `False`; not zero (when at least one bit is set) means `True`.

# **Bitwise operators**

However, there are four operators that allow you to **manipulate single bits of data**. They are called **bitwise operators**.

They cover all the operations we mentioned before in the logical context, and one additional operator. This is the `xor` (as in **exclusive or**) operator, and is denoted as `^` (caret).

Here are all of them:

- `&` (ampersand) - bitwise conjunction;
- `|` (bar) - bitwise disjunction;
- `~` (tilde) - bitwise negation;
- `^` (caret) - bitwise exclusive or (xor).

| Argument `A` | Argument `B` | `A & B` | `A | B` | `A ^ B` |
| --- | --- | --- | --- | --- |
| `0` | `0` | `0` | `0` | `0` |
| `0` | `1` | `0` | `1` | `1` |
| `1` | `0` | `0` | `1` | `1` |
| `1` | `1` | `1` | `1` | `0` |

| Argument | `~` Argument |
| --- | --- |
| `0` | `1` |
| `1` | `0` |

It compares **two bits** (0 or 1) and returns:

- **1** if the bits are **different**
- **0** if the bits are **the same**

You may be familiar with De Morgan's laws. They say that:

*The negation of a conjunction is the disjunction of the negations.*

*The negation of a disjunction is the conjunction of the negations.*

Let's write the same thing using Python:

```
not (p and q) == (not p) or (not q)

not (p or q) == (not p) and (not q)

```

Bitwise operators are stricter: they deal with **every bit separately**. If we assume that the integer variable occupies 64 bits (which is common in modern computer systems), you can imagine the bitwise operation as a 64-fold evaluation of the logical operator for each pair of bits of the arguments. This analogy is obviously imperfect, as in the real world all these 64 operations are performed at the same time (simultaneously).

The `&` operator will operate with each pair of corresponding bits separately, producing the values of the relevant bits of the result. Therefore, the result will be as follows:

| `i` | `00000000000000000000000000001111` |
| --- | --- |
| `j` | `00000000000000000000000000010110` |
| `bit = i & j` | `00000000000000000000000000000110` |

These bits correspond to the integer value of six.

logneg = not i
bitneg = ~i
It may be a bit surprising: the `bitneg` variable value is `-16`. This may seem strange, but isn't at all. If you wish to learn more, you should check out the binary numeral system and the rules governing two's complement numbers.

| `i` | `00000000000000000000000000001111` |
| --- | --- |
| `bitneg = ~i` | `11111111111111111111111111110000` |

Each of these two-argument operators can be used in **abbreviated form**. These are the examples of their equivalent notations:

| `x = x & y` | `x &= y` |
| --- | --- |
| `x = x | y` | `x |= y` |
| `x = x ^ y` | `x ^= y` |

Python doesn’t store integers in fixed 32 bits, but conceptually this pattern represents a **negative number** in two’s complement form.

In two’s complement:

- The **leftmost bit** (most significant bit) is the **sign bit**.
    - `0` = positive
    - `1` = negative

Here, the first bit is `1`, so it’s **negative**.

### Convert it back to decimal

To find the **value of a negative number** in two’s complement:

1. Invert all bits again.
2. Add 1.
3. Interpret the result as a positive number, then make it negative.

Let’s do that:

```
11111111 11111111 11111111 11110000   ← our value (~i)
invert ↓
00000000 00000000 00000000 00001111
add 1 ↓
00000000 00000000 00000000 00010000

```

This equals **16** in decimal.

Since it’s a negative number:

```
~15 = -16

```

### Quick Mental Trick

You don’t need to do the bit math every time:

> Just remember:
> 
> 
> **`~x = -(x + 1)`**
> 

### **How do we deal with single bits?**

The variable stores the information about various aspects of system operation. **Each bit of the variable stores one yes/no value**. You've also been told that only one of these bits is yours - the third (remember that bits are numbered from zero, and bit number zero is the lowest one, while the highest is number 31). The remaining bits are not allowed to change, because they're intended to store other data. Here's your bit marked with the letter `x`:

```
flag_register = 0000000000000000000000000000x000

```

x & 1 = x
x & 0 = 0

If you apply the `&` operation to the `flag_register` variable along with the following bit image:

```
00000000000000000000000000001000
```

(note the `1` at your bit's position) as the result, you obtain one of the following bit strings:

- `00000000000000000000000000001000` if your bit was set to `1`
- `0000000000000000000000000000000` if your bit was reset to `0`

Such a sequence of zeros and ones, whose task is to grab the value or to change the selected bits, is called a **bit mask**.

Let's build a bit mask to detect the state of your bit. It should point to **the third bit**. That bit has the weight of `23 = 8`. A suitable mask could be created by the following declaration:

```
the_mask = 8

```

You can also make a sequence of instructions depending on the state of your bit i here it is:

```
if flag_register & the_mask:

    # My bit is set.

else:

    # My bit is reset.

```

. **Reset your bit** - you assign a zero to the bit while all the other bits must remain unchanged; let's use the same property of the conjunction as before, but let's use a slightly different mask - exactly as below:

```
11111111111111111111111111110111

```

Note that the mask was created as a result of the negation of all the bits of `the_mask` variable. Resetting the bit is simple, and looks like this (choose the one you like more):

```
flag_register = flag_register & ~the_mask

flag_register &= ~the_mask

```

3. **Set your bit** - you assign a `1` to your bit, while all the remaining bits must remain unchanged; use the following disjunction property:

```
x | 1 = 1

x | 0 = x

```

You're now ready to set your bit with one of the following instructions:

```
flag_register = flag_register | the_mask

flag_register |= the_mask

```

**Negate your bit** - you replace a `1` with a `0` and a `0` with a `1`. You can use an interesting property of the `xor` operator:

```
x ^ 1 = ~x

x ^ 0 = x

```

and negate your bit with the following instructions:

```
flag_register = flag_register ^ the_mask

flag_register ^= the_mask

```

## Explanation of Bit Mask

# 🔴 Step 0: What is REALLY going on?

A computer **only understands bits**:

```
0 =OFF /NO /FALSE
1 =ON  /YES /TRUE

```

When you write:

```python
flag_register =37

```

The computer **stores 37 in binary**:

```
37₁₀ = 00100101₂

```

That is **8 switches** inside memory.

---

# 🔴 Step 1: One integer = many switches

Imagine this number as **a row of light switches**:

```
Bitposition →76543210
Switch state →00100101

```

Each switch controls **one independent feature**.

Example meaning:

- bit 0 → engine ON/OFF
- bit 1 → brake ON/OFF
- bit 2 → ABS ON/OFF
- bit 3 → YOUR feature 👈
- bit 4 → airbag ON/OFF
- …

👉 **One number = many boolean values**

This is why we use bits.

---

# 🔴 Step 2: What is “bit 3”?

Bits are counted **from the right** starting at **0**.

```
... 2³2²2¹2⁰
...  8421

```

So:

- bit 0 → value `1`
- bit 1 → value `2`
- bit 2 → value `4`
- bit 3 → value `8` 👈

---

# 🔴 Step 3: Why `the_mask = 8`?

A **mask** is just another number where:

- `1` = “touch this bit”
- `0` = “ignore this bit”

Mask for bit 3:

```
00001000  (decimal8)

```

So:

```python
the_mask =8

```

Means:

> “I want to operate ONLY on bit 3.”
> 

---

# 🔴 Step 4: Checking your bit (READ ONLY)

### Operation:

```python
flag_register & the_mask

```

### Why AND (`&`)?

Because:

```
1 & 1 = 1
1 & 0 = 0
0 & 1 = 0
0 & 0 = 0

```

### Visual example

Assume:

```
flag_register =00101101
the_mask      =00001000

```

AND operation:

```
00101101
00001000
---------
00001000   ← only bit 3 survives

```

### Result:

- `0` → bit OFF
- `8` → bit ON

That’s why:

```python
if flag_register & the_mask:
print("bit is ON")

```

---

# 🔴 Step 5: Reset (CLEAR) your bit

### Goal:

> “Turn OFF bit 3, don’t touch others.”
> 

### Step 1: Invert the mask

```
the_mask      = 00001000
~the_mask     = 11110111

```

### Step 2: AND with flag_register

Why AND?

```
x &1 =x   (keep)
x &0 =0   (clear)

```

### Visual:

```
flag_register = 00101101
~the_mask    = 11110111
---------------------
result       = 00100101

```

✔ bit 3 → forced to 0

✔ others unchanged

### Code:

```python
flag_register &= ~the_mask

```

---

# 🔴 Step 6: Set your bit

### Goal:

> “Turn ON bit 3, don’t touch others.”
> 

### Why OR (`|`)?

```
x |1 =1
x |0 = x

```

### Visual:

```
flag_register = 00100101
the_mask     = 00001000
---------------------
result       = 00101101

```

### Code:

```python
flag_register |= the_mask

```

---

# 🔴 Step 7: Toggle (flip) your bit

### Why XOR (`^`)?

```
x ^1 = flip
x ^0 = same

```

### Visual:

```
flag_register = 00101101
the_mask     = 00001000
---------------------
result       = 00100101

```

### Code:

```python
flag_register ^= the_mask

```

---

# 🔴 Step 8: Why Shifts (`<<` and `>>`) Exist

### Left shift `<<`

```
1 << 3 = 00000001 → 00001000

```

So:

```python
1 << bit_position

```

**Creates a mask automatically**

✔ safer

✔ readable

✔ used everywhere

---

### Right shift `>>`

```
00101000 >> 3 = 00000101

```

Used to:

- Extract values
- Divide by powers of 2

---

# 🔴 Step 9: Real ECU Example (Important)

```python
ENGINE_ON   =1 <<0
ABS_ON      =1 <<1
AIRBAG_ON   =1 <<2
MY_FEATURE  =1 <<3

```

Usage:

```python
flags |= MY_FEATURE# enable
flags &= ~MY_FEATURE# disable
flags ^= MY_FEATURE# toggle

```

---

# 🧠 FINAL MENTAL MODEL (THIS IS THE KEY)

> A bit mask is a stencil.
> 
> 
> You place it over a number to **see or change only selected holes**.
> 

## Binary left shift and binary right shift

Python offers yet another operation relating to single bits: **shifting**. This is applied only to **integer** values, and you mustn't use floats as arguments for it.

You already apply this operation very often and quite unconsciously. How do you multiply any number by ten? Take a look:

12345 × 10 = 123450

As you can see, **multiplying by ten is in fact a shift** of all the digits to the left and filling the resulting gap with zero.

Division by ten? Take a look:

12340 ÷ 10 = 1234

Dividing by ten is nothing but shifting the digits to the right.

The same kind of operation is performed by the computer, but with one difference: as two is the base for binary numbers (not 10), **shifting a value one bit to the left thus corresponds to multiplying it by two**; respectively, **shifting one bit to the right is like dividing by two** (notice that the rightmost bit is lost).

The **shift operators** in Python are a pair of **digraphs**: `<<` and `>>`, clearly suggesting in which direction the shift will act.

value << bits
value >> bits

The final `print()` invocation produces the following output:

```
17 68 8
```

**output**

Note:

- `17 >> 1` → `17 // 2` (**17** floor-divided by **2 to the power of 1**) → `8` (shifting to the right by one bit is the same as integer division by two)
- `17 << 2` → `17 * 4` (**17** multiplied by **2 to the power of 2**) → `68` (shifting to the left by two bits is the same as integer multiplication by four)

---

And here is the **updated priority table**, containing all the operators introduced so far:

| Priority | Operator |  |
| --- | --- | --- |
| 1 | `~`, `+`, `-` | unary |
| 2 | `**` |  |
| 3 | `*`, `/`, `//`, `%` |  |
| 4 | `+`, `-` | binary |
| 5 | `<<`, `>>` |  |
| 6 | `<`, `<=`, `>`, `>=` |  |
| 7 | `==`, `!=` |  |
| 8 | `&` |  |
| 9 | `|` |  |
| 10 | `=`, `+=`, `-=`, `*=`, `/=`, `%=`, `&=`, `^=`, `|=`, `>>=`, `<<=` |  |

# **Key takeaways**

1. Python supports the following logical operators:

- `and` → if both operands are true, the condition is true, e.g., `(True and True)` is `True`,
- `or` → if any of the operands are true, the condition is true, e.g., `(True or False)` is `True`,
- `not` → returns false if the result is true, and returns true if the result is false, e.g., `not True` is `False`.

2. You can use bitwise operators to manipulate single bits of data. The following sample data:

- `x = 15`, which is `0000 1111` in binary,
- `y = 16`, which is `0001 0000` in binary.

will be used to illustrate the meaning of bitwise operators in Python. Analyze the examples below:

- `&` does a *bitwise and*, e.g., `x & y = 0`, which is `0000 0000` in binary,
- `|` does a *bitwise or*, e.g., `x | y = 31`, which is `0001 1111` in binary,
- `˜`  does a *bitwise not*, e.g., `˜ x = 240`, which is `1111 0000` in binary,
- `^` does a *bitwise xor*, e.g., `x ^ y = 31`, which is `0001 1111` in binary,
- `>>` does a *bitwise right shift*, e.g., `y >> 1 = 8`, which is `0000 1000` in binary,
- `<<` does a *bitwise left shift*, e.g., `y << 3 =` , which is `1000 0000` in binary,
- `16` (decimal from signed 2's complement) -- read more about the [Two's complement](https://en.wikipedia.org/wiki/Two%27s_complement) operation.

So far, you've learned how to declare variables that are able to store exactly one given value at a time. Such variables are sometimes called **scalars** by analogy with mathematics. All the variables you've used so far are actually scalars.

Think of how convenient it would be to declare a variable that could **store more than one value**. For example, a hundred, or a thousand or even ten thousand. It would still be one and the same variable, but very wide and capacious. Sounds appealing? Perhaps, but how would it handle such a container full of different values? How would it choose just the one you need?

Let's create a variable called `numbers`; it's assigned with not just one number, but is filled with a list consisting of five values (note: the **list starts with an open square bracket and ends with a closed square bracket**; the space between the brackets is filled with five numbers separated by commas).

**`numbers` is a list consisting of five values, all of them numbers**. We can also say that this statement creates a list of length equal to five (as in there are five elements inside it).

Python has adopted a convention stating that the elements in a list are **always numbered starting from zero**. This means that the item stored at the beginning of the list will have the number zero. Since there are five elements in our list, the last of them is assigned the number four. Don't forget this.

we have to state the following: our **list is a collection of elements, but each element is a scalar**.

The value inside the brackets which selects one element of the list is called an **index**, while the operation of selecting an element from the list is known as **indexing**.

Note: all the indices used so far are literals. Their values are fixed at runtime, but **any expression can be the index**, too. This opens up lots of possibilities.

## **The len() function**

The **length of a list** may vary during execution. New elements may be added to the list, while others may be removed from it. This means that the list is a very dynamic entity

The function takes the **list's name as an argument, and returns the number of elements currently stored** inside the list (in other words - the list's length).

# **Removing elements from a list**

Any of the list's elements may be **removed** at any time - this is done with an instruction named `del` (delete). Note: it's an **instruction**, not a function.

You have to point to the element to be removed - it'll vanish from the list, and the list's length will be reduced by one.

Look at the snippet below. Can you guess what output it will produce? Run the program in the editor and check.

```
del numbers[1]
print(len(numbers))
print(numbers)

```

**You can't access an element which doesn't exist** - you can neither get its value nor assign it a value. Both of these instructions will cause runtime errors now:

# **Negative indices are legal**

It may look strange, but negative indices are legal, and can be very useful.

An element with an index equal to `-1` is **the last one in the list**.

```
print(numbers[-1])
```

Similarly, the element with an index equal to `-2` is **the one before last in the list**.

```
print(numbers[-2])
```

The example snippet will output `2`.

The last accessible element in our list is `numbers[-4]` (the first one) - don't try to go any further!

```bash
hat_list = [1, 2, 3, 4, 5]  # This is an existing list of numbers hidden in the hat.

# Step 1: write a line of code that prompts the user
# to replace the middle number with an integer number entered by the user.

user_input = int(input("Enter the middle number"))

hat_list[2] = user_input

print(f"hat_list : {hat_list}")

# Step 2: write a line of code that removes the last element from the list.

del hat_list[-1]

# Step 3: write a line of code that prints the length of the existing list.

print(f"hat_list : {hat_list}")

print(len(hat_list))
```

**Functions vs. methods**

A **method is a specific kind of function** - it behaves like a function and looks like a function, but differs in the way in which it acts, and in its invocation style.

A **function doesn't belong to any data** - it gets data, it may create new data and it (generally) produces a result.

A method does all these things, but is also able to **change the state of a selected entity**.

**A method is owned by the data it works for, while a function is owned by the whole code**.

This also means that invoking a method requires some specification of the data from which the method is invoked.

result = function(arg)

The function takes an argument, does something, and returns a result.

A typical method invocation usually looks like this:

```
result =data.method(arg)
```

Note: the name of the method is preceded by the name of the data which owns the method. Next, you add a **dot**, followed by the **method name**, and a pair of **parenthesis enclosing the arguments**.

The method will behave like a function, but can do something more - it can **change the internal state of the data** from which it has been invoked.

You may ask: why are we talking about methods, not about lists?

This is an essential issue right now, as we're going to show you how to add new elements to an existing list. This can be done with methods owned by all the lists, not by functions.

### **Adding elements to a list: append() and insert()**

```bash
list.append(value)
```

Such an operation is performed by a method named `append()`. It takes its argument's value and puts it **at the end of the list** which owns the method.

The list's length then increases by one.

The `insert()` method is a bit smarter - it can add a new element **at any place in the list**, not only at the end.

```
list.insert(location, value)
```

It takes two arguments:

- the first shows the required location of the element to be inserted; note: all the existing elements that occupy locations to the right of the new element (including the one at the indicated position) are shifted to the right, in order to make space for the new element;
- the second is the element to be inserted.

```bash
numbers = [111, 7, 2, 1]
print(len(numbers))
print(numbers)

###

numbers.append(4)

print(len(numbers))
print(numbers)

###

numbers.insert(0, 222)
print(len(numbers))
print(numbers)

Output : 
4
[111, 7, 2, 1]
5
[111, 7, 2, 1, 4]
6
[222, 111, 7, 2, 1, 4]
```

You need a variable whose sum will be stored and initially assigned a value of `0` - its name will be `total`. (Note: we're not going to name it `sum` as Python uses the same name for one of its built-in functions - `sum()`. **Using the same name would generally be considered a bad practice**.) Then you add to it all the elements of the list using the `for` loop. Take a look at the snippet in the editor.

# **Lists in action**

Let's leave lists aside for a short moment and look at one intriguing issue.

Imagine that you need to rearrange the elements of a list, i.e., reverse the order of the elements: the first and the fifth as well as the second and fourth elements will be swapped. The third one will remain untouched.

Question: how can you swap the values of two variables?

Take a look at the snippet:

```
variable_1 = 1

variable_2 = 2

variable_2 = variable_1

variable_1 = variable_2

```

If you do something like this, you would **lose the value previously stored** in `variable_2`. Changing the order of the assignments will not help. You need a **third variable that serves as an auxiliary storage**.

This is how you can do it:

```
variable_1 = 1
variable_2 = 2

auxiliary = variable_1
variable_1 = variable_2
variable_2 =auxiliary
```

Python offers a more convenient way of doing the swap - take a look:

```
variable_1 = 1
variable_2 = 2

variable_1, variable_2 = variable_2, variable_1

```

Clear, effective and elegant - isn't it?

my_list = [10, 1, 8, 3, 5]

my_list[0] , my_list[4] = my_list[4] , my_list[0]
my_list[1] , my_list[3] = my_list[3] , my_list[1]

print(my_list)

`[5, 3, 8, 1, 10]`

It looks fine with five elements.

Will it still be acceptable with a list containing 100 elements? No, it won't.

Can you use the `for` loop to do the same thing automatically, irrespective of the list's length? Yes, you can.

my_list = [10, 1, 8, 3, 5]
length = len(my_list)

for i in range(length // 2):
print(my_list[i])
print(my_list[length - i - 1])
my_list[i], my_list[length - i - 1] = my_list[length - i - 1], my_list[i]

print(my_list)

Output 

```
10
5
1
3
[5, 3, 8, 1, 10]
```

1. The **list is a type of data** in Python used to **store multiple objects**. It is an **ordered and mutable collection** of comma-separated items between square brackets, e.g.:

my_list = [1, None, True, "I am a string", 256, 0]

Lists can be **indexed and updated**, e.g.:

```
my_list = [1, None, True, 'I am a string', 256, 0]

print(my_list[3])  # outputs: I am a string

print(my_list[-1])  # outputs: 0

my_list[1] = '?'

print(my_list)  # outputs: [1, '?', True, 'I am a string', 256, 0]

my_list.insert(0, "first")

my_list.append("last")

print(my_list)  # outputs: ['first', 1, '?', True, 'I am a string', 256, 0, 'last']

```

3. Lists can be **nested**, e.g.:

`my_list = [1, 'a', ["list", 64, [0, 1], False]]`

```
You will learn more about nesting in module 3.1.7 - for the time being, we just want you to be aware that something like this is possible, too.

4. List elements and lists can be deleted, e.g.:

my_list = [1, 2, 3, 4]
del my_list[2]
print(my_list)  # outputs: [1, 2, 4]

del my_list  # deletes the whole list

```

Again, you will learn more about this in module 3.1.6 - don't worry. For the time being just try to experiment with the above code and check how changing it affects the output.

5. Lists can be **iterated** through using the `for` loop, e.g.:

```
my_list = ["white", "purple", "blue", "yellow", "green"]

for color in my_list:

    print(color)

```

The `len()` function may be used to **check the list's length**, e.g.:

```
my_list = ["white", "purple", "blue", "yellow", "green"]

print(len(my_list))  # outputs 5

del my_list[2]

print(len(my_list))  # outputs 4

```

A typical **function** invocation looks as follows: `result = function(arg)`, while a typical **method** invocation looks like this:`result = data.method(arg)`.

lst = [1, 2, 3, 4, 5]
lst.insert(1, 6)
del lst[0]
lst.append(1)

print(lst)

```
lst = []
del lst
print(lst)

```

Check

`NameError: name 'lst' is not defined`

```
lst = [1, [2, 3], 4]
print(lst[1])
print(len(lst))

```

Check

`[2, 3]
3`

```
lst = [1, 2, 3, 4, 5]
lst_2 = []
add = 0

for number in lst:
    add += number
    lst_2.append(add)

print(lst_2)

```

Check

`[1, 3, 6, 10, 15]`

## **The bubble sort**

Now that you can effectively juggle the elements of lists, it's time to learn how to **sort** them. Many sorting algorithms have been invented so far, which differ a lot in speed, as well as in complexity. We are going to show you a very simple algorithm, easy to understand, but unfortunately not too efficient, either. It's used very rarely, and certainly not for large and extensive lists.

Let's say that a list can be sorted in two ways:

- increasing (or more precisely - non-decreasing) - if in every pair of adjacent elements, the former element is not greater than the latter;
- decreasing (or more precisely - non-increasing) - if in every pair of adjacent elements, the former element is not less than the latter.

In the following sections, we'll sort the list in increasing order, so that the numbers will be ordered from the smallest to the largest.

Here's the list:

| 8 | 10 | 6 | 2 | 4 |
| --- | --- | --- | --- | --- |

We'll try to use the following approach: we'll take the first and the second elements and compare them; if we determine that they're in the wrong order (i.e., the first is greater than the second), we'll swap them round; if their order is valid, we'll do nothing. A glance at our list confirms the latter - the elements 01 and 02 are in the proper order, as in `8 < 10`.

Now look at the second and the third elements. They're in the wrong positions. We have to swap them:

| 8 | **6** | **10** | 2 | 4 |
| --- | --- | --- | --- | --- |

We go further, and look at the third and the fourth elements. Again, this is not what it's supposed to be like. We have to swap them:

| 8 | 6 | **2** | **10** | 4 |
| --- | --- | --- | --- | --- |

Now we check the fourth and the fifth elements. Yes, they too are in the wrong positions. Another swap occurs:

| 8 | 6 | 2 | **4** | **10** |
| --- | --- | --- | --- | --- |

The first pass through the list is already finished. We're still far from finishing our job, but something curious has happened in the meantime. The largest element, `10`, has already gone to the end of the list. Note that this is the **desired place** for it. All the remaining elements form a picturesque mess, but this one is already in place.

Now, for a moment, try to imagine the list in a slightly different way - namely, like this:

10

---

4

---

2

---

6

---

8

---

Look - `10` is at the top. We could say that it floated up from the bottom to the surface, just like the **bubble in a glass of champagne**. The sorting method derives its name from the same observation - it's called a **bubble sort**.

As you can see, the essence of this algorithm is simple: **we compare the adjacent elements, and by swapping some of them, we achieve our goal**.

```bash
my_list = [2,10,6,8]

swapped = True

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i+1] = my_list[i+1],my_list[i]

print(my_list)

Output : [2, 6, 8, 10]

```

If you want Python to sort your list, you can do it like this:

```
my_list = [8, 10, 6, 2, 4]
my_list.sort()
print(my_list)
```

```bash
my_list = []
swapped = True
num = int(input("How many elements do you want to sort: "))

for i in range(num):
    val = float(input("Enter a list element: "))
    my_list.append(val)

while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

print("\nSorted:")
print(my_list)

```

# **Key takeaways**

1. You can use the `sort()` method to sort elements of a list, e.g.:

```
lst = [5, 3, 1, 2, 4]

print(lst)

lst.sort()

print(lst)  # outputs: [1, 2, 3, 4, 5]

```

2. There is also a list method called `reverse()`, which you can use to reverse the list, e.g.:

```
lst = [5, 3, 1, 2, 4]

print(lst)

lst.reverse()

print(lst)  # outputs: [4, 2, 1, 3, 5]

```

We want you to memorize it - it may affect your future programs, and cause severe problems if forgotten or overlooked.

### **The inner life of lists**

The program:

- creates a one-element list named `list_1`;
- assigns it to a new list named `list_2`;
- changes the only element of `list_1`;
- prints out `list_2`.

The surprising part is the fact that the program will output: `[2]`, not `[1]`, which seems to be the obvious solution.

Lists (and many other complex Python entities) are stored in different ways than ordinary (scalar) variables.

You could say that:

- the name of an ordinary variable is the **name of its content**;
- the name of a list is the name of a **memory location where the list is stored**.

Read these two lines once more - the difference is essential for understanding what we are going to talk about next.

The assignment: `list_2 = list_1` copies the name of the array, not its contents. In effect, the two names (`list_1` and `list_2`) identify the same location in the computer memory. Modifying one of them affects the other, and vice versa.

How do you cope with that?

# **Powerful slices**

Fortunately, the solution is at your fingertips - its name is the **slice**.

A slice is an element of Python syntax that allows you to **make a brand new copy of a list, or parts of a list**.

It actually copies the list's contents, not the list's name.

This is exactly what you need. Take a look at the snippet below:

```
list_1 = [1]
list_2 = list_1[:]
list_1[0] = 2
print(list_2)

```

Its output is `[1]`.

This inconspicuous part of the code described as `[:]` is able to produce a brand new list.

---

One of the most general forms of the slice looks as follows:

```
my_list[start:end]
```

As you can see, it resembles indexing, but the colon inside makes a big difference.

A slice of this form **makes a new (target) list, taking elements from the source list - the elements of the indices from start to `end - 1`**.

Note: not to `end` but to `end - 1`. An element with an index equal to `end` is the first element which **does not take part in the slicing**.

Using negative values for both start and end is possible (just like in indexing).

Take a look at the snippet:

```
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:3]
print(new_list)

```

The `new_list` list will have `end - start` (3 - 1 = 2) elements - the ones with indices equal to `1` and `2` (but not `3`).

The snippet's output is: `[8, 6]`

# Copying the entire list.

list_1 = [1]
list_2 = list_1[:]
list_1[0] = 2
print(list_2)

# Copying some part of the list.

my_list = [10, 8, 6, 4, 2]
new_list = my_list[4:5]
print(new_list)

Play with this

Output : 

```
[1]
[2]
```

# **Slices - negative indices**

Look at the snippet below:

```
my_list[start:end]

```

To repeat:

- `start` is the index of the first element **included in the slice**;
- `end` is the index of the first element **not included in the slice.**

This is how **negative indices** work with the slice:

```
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:-1]
print(new_list)

```

The snippet's output is:

```
[8, 6, 4]
```

If the `start` specifies an element lying further than the one described by the `end` (from the list's beginning point of view), the slice will be **empty**:

```
my_list = [10, 8, 6, 4, 2]
new_list = my_list[-1:1]
print(new_list)

```

The snippet's output is:

```
[]
```

# **Slices: continued**

If you omit the `start` in your slice, it is assumed that you want to get a slice beginning at the element with index `0`.

In other words, the slice of this form:

```
my_list[:end]

```

is a more compact equivalent of:

```
my_list[0:end]

```

Look at the snippet below:

```
my_list = [10, 8, 6, 4, 2]
new_list = my_list[:3]
print(new_list)

```

This is why its output is: `[10, 8, 6]`.

Similarly, if you omit the `end` in your slice, it is assumed that you want the slice to end at the element with the index `len(my_list)`.

In other words, the slice of this form:

```
my_list[start:]

```

is a more compact equivalent of:

```
my_list[start:len(my_list)]

```

Look at the following snippet:

```
my_list = [10, 8, 6, 4, 2]
new_list = my_list[3:]
print(new_list)

```

Its output is therefore:

```
[4, 2]
```

my_list = [10, 8, 6, 4, 2]
new_list = my_list[-2:]
print(new_list)

`[4, 2]`

my_list = [10, 8, 6, 4, 2]
del my_list[:]
print(my_list)

my_list = [10, 8, 6, 4, 2]
del my_list
print(my_list)

Output : 

```
[]
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    print(my_list)
NameError: name 'my_list' is not defined
```

# **The in and not in operators**

Python offers two very powerful operators, able to **look through the list in order to check whether a specific value is stored inside the list or not**.

These operators are:

```
elem in my_list
elem not in my_list
```

Largest Number: 

my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]

for i in my_list[1:]:
if i > largest:
largest = i

print(largest)

Find the Number

```bash
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
to_find = 5
found = False

for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

if found:
    print("Element found at index", i)
else:
    print("absent")

```

Hits

```bash
drawn = [5, 11, 9, 42, 3, 49]
bets = [3, 7, 11, 42, 34, 49]
hits = 0

for number in bets:
    if number in drawn:
        hits +=1
        
print(hits)
```

Output : 

`4`

## Lab

```bash
my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
#
# Write your code here.
#

unique_list = []

for number in my_list:
    if number in unique_list:
        continue
    else:
        unique_list.append(number)
        
my_list = unique_list[:]
print("The list with unique elements only:")
print(my_list)
```

## ❌ Common misunderstanding

```python
del list_2

```

People think:

> “list is deleted”
> 

Reality:

> ❌ Only the variable is deleted
> 
> 
> ✅ The list remains as long as **at least one reference exists**
> 

```bash
list_1 = ["A", "B", "C"]
list_2 = list_1
list_3 = list_2

del list_1[0]
del list_2

print(list_3)
```

Out Put : [’B’,’C’]

# **Key takeaways**

1. If you have a list `l1`, then the following assignment: `l2 = l1` does not make a copy of the `l1` list, but makes the variables `l1` and `l2` **point to one and the same list in memory**. For example:

```
vehicles_one = ['car', 'bicycle', 'motor']

print(vehicles_one) # outputs: ['car', 'bicycle', 'motor']

vehicles_two = vehicles_one

del vehicles_one[0] # deletes 'car'

print(vehicles_two) # outputs: ['bicycle', 'motor']

```

2. If you want to copy a list or part of the list, you can do it by performing **slicing**:

```
colors = ['red', 'green', 'orange']

copy_whole_colors = colors[:]  # copy the entire list

copy_part_colors = colors[0:2]  # copy part of the list

```

3. You can use **negative indices** to perform slices, too. For example:

```
sample_list = ["A", "B", "C", "D", "E"]

new_list = sample_list[2:-1]

print(new_list)  # outputs: ['C', 'D']

```

4. The `start` and `end` parameters are **optional** when performing a slice: `list[start:end]`, e.g.:

```
my_list = [1, 2, 3, 4, 5]

slice_one = my_list[2: ]

slice_two = my_list[ :2]

slice_three = my_list[-2: ]

print(slice_one)  # outputs: [3, 4, 5]

print(slice_two)  # outputs: [1, 2]

print(slice_three)  # outputs: [4, 5]

```

5. You can **delete slices** using the `del` instruction:

```
my_list = [1, 2, 3, 4, 5]

del my_list[0:2]

print(my_list)  # outputs: [3, 4, 5]

del my_list[:]

print(my_list)  # deletes the list content, outputs: []

```

6. You can test if some items **exist in a list or not** using the keywords `in` and `not in`, e.g.:

```
my_list = ["A", "B", 1, 2]

print("A" in my_list)  # outputs: True

print("C" not in my_list)  # outputs: True

print(2 not in my_list)  # outputs: False

```

**Exercise 1**

What is the output of the following snippet?

```
list_1 = ["A", "B", "C"]
list_2 = list_1
list_3 = list_2

del list_1[0]
del list_2[0]

print(list_3)

```

**Exercise 2**

What is the output of the following snippet?

```
list_1 = ["A", "B", "C"]
list_2 = list_1
list_3 = list_2

del list_1[0]
del list_2

print(list_3)

```

`['B', 'C']`

**Exercise 3**

What is the output of the following snippet?

```
list_1 = ["A", "B", "C"]
list_2 = list_1
list_3 = list_2

del list_1[0]
del list_2[:]

print(list_3)

```

`[]`

**Exercise 4**

What is the output of the following snippet?

```
list_1 = ["A", "B", "C"]
list_2 = list_1[:]
list_3 = list_2[:]

del list_1[0]
del list_2[0]

print(list_3)
```

`['A', 'B', 'C']`

**Exercise 5**

Insert `in` or `not in` instead of `???` so that the code outputs the expected result.

```
my_list = [1, 2, "in", True, "ABC"]

print(1 ??? my_list)  # outputs True
print("A" ??? my_list)  # outputs True
print(3 ??? my_list)  # outputs True
print(False ??? my_list)  # outputs False
```

`my_list = [1, 2, "in", True, "ABC"]

print(1 in my_list)  # outputs True
print("A" not in my_list)  # outputs True
print(3 not in my_list)  # outputs True
print(False in my_list)  # outputs False`

The same effect may be achieved by means of a **list comprehension**, the special syntax used by Python in order to fill massive lists.

A list comprehension is actually a list, but **created on-the-fly during program execution, and is not described statically**.

Take a look at the snippet:

```
row = [WHITE_PAWN for i in range(8)]

```

The part of the code placed inside the brackets specifies:

- the data to be used to fill the list (`WHITE_PAWN`)
- the clause specifying how many times the data occurs inside the list (`for i in range(8)`)

---

Let us show you some other **list comprehension examples**:

Example #1:

```
squares = [x ** 2 for x in range(10)]

```

The snippet produces a ten-element list filled with squares of ten integer numbers starting from zero (0, 1, 4, 9, 16, 25, 36, 49, 64, 81)

Example #2:

```
twos = [2 ** i for i in range(8)]

```

The snippet creates an eight-element array containing the first eight powers of two (1, 2, 4, 8, 16, 32, 64, 128)

Example #3:

```
odds = [x for x in squares if x % 2 != 0 ]

```

The snippet makes a list with only the odd elements of the `squares` list.

squares = [x ** 2 for x in range(10)]

print(squares)

odds = [x for x in squares if x % 2 != 0 ]

print(odds)

Output : 

```
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
[1, 9, 25, 49, 81]
```

# **Lists in lists: two-dimensional arrays**

Let's also assume that a **predefined symbol** named `EMPTY` designates an empty field on the chessboard.

So, if we want to create a list of lists representing the whole chessboard, it may be done in the following way:

```
board = []

for i in range(8):

    row = [EMPTY for i in range(8)]

    board.append(row)

```

Note:

- the inner part of the loop creates a row consisting of eight elements (each of them equal to `EMPTY`) and appends it to the `board` list;
- the outer part repeats it eight times;
- in total, the `board` list consists of 64 elements (all equal to `EMPTY`)

The `board` variable is now a **two-dimensional array**. It's also called, by analogy to algebraic terms, a **matrix**.

As list comprehensions can be **nested**, we can shorten the board creation in the following way:

```
board = [[EMPTY for i in range(8)] for j in range(8)]

```

The inner part creates a row, and the outer part builds a list of rows.

```bash
#chess block

EMPTY = "-"
ROOK = "ROOK"
board = []

for i in range(8):
    row = [EMPTY for i in range(8)]
    board.append(row)

board[0][0] = ROOK
board[0][7] = ROOK
board[7][0] = ROOK
board[7][7] = ROOK

print(board)

```

OutPut : 

`[['ROOK', '-', '-', '-', '-', '-', '-', 'ROOK'], ['-', '-', '-', '-', '-', '-', '-', '-'], ['-', '-', '-', '-', '-', '-', '-', '-'], ['-', '-', '-', '-', '-', '-', '-', '-'], ['-', '-', '-', '-', '-', '-', '-', '-'], ['-', '-', '-', '-', '-', '-', '-', '-'], ['-', '-', '-', '-', '-', '-', '-', '-'], ['ROOK', '-', '-', '-', '-', '-', '-', 'ROOK']]`

# **Multidimensional nature of lists: advanced applications**

Let's go deeper into the multidimensional nature of lists. To find any element of a two-dimensional list, you have to use two *coordinates*:

- a vertical one (row number)
- and a horizontal one (column number).

Imagine that you develop a piece of software for an automatic weather station. The device records the air temperature on an hourly basis and does it throughout the month. This gives you a total of 24 × 31 = 744 values. Let's try to design a list capable of storing all these results.

First, you have to decide which data type would be adequate for this application. In this case, a `float` would be best, since this thermometer is able to measure the temperature with an accuracy of 0.1 ℃.

Then you take an arbitrary decision that the rows will record the readings every hour on the hour (so the row will have 24 elements) and each of the rows will be assigned to one day of the month (let's assume that each month has 31 days, so you need 31 rows). Here's the appropriate pair of comprehensions (`h` is for hour, `d` for day):

```
temps = [[0.0 for h in range(24)] for d in range(31)]

```

The whole matrix is filled with zeros now. You can assume that it's updated automatically using special hardware agents. The thing you have to do is to wait for the matrix to be filled with measurements.

---

Now it's time to determine the monthly average noon temperature. Add up all 31 readings recorded at noon and divide the sum by 31. You can assume that the midnight temperature is stored first. Here's the relevant code:

```
temps = [[0.0 for h in range(24)] for d in range(31)]

#

# The matrix is magically updated here.

#

total = 0.0

for day in temps:

    total += day[11]

average = total / 31

print("Average temperature at noon:", average)

```

Note: the `day` variable used by the `for` loop is not a scalar - each pass through the `temps` matrix assigns it with the subsequent rows of the matrix; hence, it's a list. It has to be indexed with `11` to access the temperature value measured at noon.

---

Now find the highest temperature during the whole month - see the code:

```
temps = [[0.0 for h in range(24)] for d in range(31)]

#

# The matrix is magically updated here.

#

highest = -100.0

for day in temps:

    for temp in day:

    if temp > highest:

    highest = temp

print("The highest temperature was:", highest)

```

Note:

- the `day` variable iterates through all the rows in the `temps` matrix;
- the `temp` variable iterates through all the measurements taken in one day.

---

Now count the days when the temperature at noon was at least 20 ℃:

```
temps = [[0.0 for h in range(24)] for d in range(31)]

#

# The matrix is magically updated here.

#

hot_days = 0

for day in temps:

    if day[11] > 20.0:

    hot_days += 1

print(hot_days, "days were hot.")

```

# **Three-dimensional arrays**

Python does not limit the depth of list-in-list inclusion. Here you can see an example of a three-dimensional array:

Imagine a hotel. It's a huge hotel consisting of three buildings, 15 floors each. There are 20 rooms on each floor. For this, you need an array which can collect and process information on the occupied/free rooms.

First step - the type of the array's elements. In this case, a Boolean value (`True`/`False`) would fit.

Step two - calm analysis of the situation. Summarize the available information: three buildings, 15 floors, 20 rooms.

Now you can create the array:

```
rooms = [[[False for r in range(20)] for f in range(15)] for t in range(3)]

```

The first index (`0` through `2`) selects one of the buildings; the second (`0` through `14`) selects the floor, the third (`0` through `19`) selects the room number. All rooms are initially free.

Now you can book a room for two newlyweds: in the second building, on the tenth floor, room 14:

```
rooms[1][9][13] = True

```

and release the second room on the fifth floor located in the first building:

```
rooms[0][4][1] = False

```

Check if there are any vacancies on the 15th floor of the third building:

```
vacancy = 0

for room_number in range(20):

    if not rooms[2][14][room_number]:

    vacancy += 1

```

The `vacancy` variable contains `0` if all the rooms are occupied, or the number of available rooms otherwise.

Congratulations! You've made it to the end of the module. Keep up the good work!

```bash
rooms = [[[False for k in range(20)]for j in range(15)]for i in range(3)]

rooms[1][9][13] = True
rooms[2][14][19] = True 

print(rooms)

vacancy = 0

for room_number in range(20):
    if not rooms[2][14][room_number]:
        vacancy += 1
        
print(vacancy)
        
```

Output : 

```
[[[False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]], [[False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, True, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]], [[False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, True]]]
19
```

# **Key takeaways**

1. **List comprehension** allows you to create new lists from existing ones in a concise and elegant way. The syntax of a list comprehension looks as follows:

```
[expression for element in list if conditional]

```

which is actually an equivalent of the following code:

```
for element in list:
    if conditional:
        expression

```

Here's an example of a list comprehension ‒ the code creates a five-element list filled with the first five natural numbers raised to the power of 3:

```
cubed = [num ** 3 for num in range(5)]

print(cubed)  # outputs: [0, 1, 8, 27, 64]

```

2. You can use **nested lists** in Python to create **matrices** (i.e., two-dimensional lists). For example:

![Table - a two-dimensional array](https://edube.org/uploads/media/default/0001/01/9c20da970fc3b140efa05e507050d181482477ab.png)

```
# A four-column/four-row table ‒ a two dimensional array (4x4)

table = [[":(", ":)", ":(", ":)"],

 [":)", ":(", ":)", ":)"],

 [":(", ":)", ":)", ":("],

 [":)", ":)", ":)", ":("]]

print(table)

print(table[0][0])  # outputs: ':('

print(table[0][3])  # outputs: ':)'

```

3. You can nest as many lists in lists as you want, thereby creating n-dimensional lists, e.g., three-, four- or even sixty-four-dimensional arrays. For example:

![Cube - a three-dimensional array](https://edube.org/uploads/media/default/0001/01/c2db5fba6dddfb6606c305c21a0445c516c99a7f.png)

```
# Cube - a three-dimensional array (3x3x3)

cube = [[[':(', 'x', 'x'],

 [':)', 'x', 'x'],

 [':(', 'x', 'x']],

    [[':)', 'x', 'x'],

 [':(', 'x', 'x'],

 [':)', 'x', 'x']],

    [[':(', 'x', 'x'],

 [':)', 'x', 'x'],

 [':)', 'x', 'x']]]

print(cube)

print(cube[0][0][0])  # outputs: ':('

print(cube[2][2][0])  # outputs: ':)'

```

# **Congratulations! You have completed Module 3.**

Well done! You've reached the end of Module 3 and completed a major milestone in your Python programming education. Here's a short summary of the objectives you've covered and got familiar with in Module 3:

- Boolean values to compare different values and control the execution paths using the `if` and `if-else` instructions;
- the utilization of loops (`while` and `for`) and how to control their behavior using the `break` and `continue` instructions;
- the difference between logical and bitwise operations;
- the concept of lists and list processing, including the iteration provided by the `for` loop, and slicing;
- the idea of multi-dimensional arrays.

You are now ready to take the module quiz and attempt the final challenge: Module 3 Test, which will help you gauge what you've learned so far.

# **Python Essentials 1:Module 4**

**Functions, Tuples, Dictionaries, Exceptions, and Data Processing**

In this module, you will cover the following topics:

- code structuring and the concept of function;
- function invocation and returning a result from a function;
- name scopes and variable shadowing;
- tuples and their purpose, constructing and using tuples;
- dictionaries and their purpose, constructing and using dictionaries;
- exceptions – the *try* statement and the *except* clause, Python built-in exceptions, code testing and debugging.

A good and attentive developer **divides the code** (or more accurately: the problem) into well-isolated pieces, and **encodes each of them in the form of a function**.

This considerably simplifies the work of the program, because each piece of code can be encoded separately, and tested separately. The process described here is often called **decomposition**.

We can now state the second condition: **if a piece of code becomes so large that reading and understating it may cause a problem, consider dividing it into separate, smaller problems, and implement each of them in the form of a separate function**.

This decomposition continues until you get a set of short functions, easy to understand and test.

This is what the simplest function definition looks like:

```
def function_name():
    function_body

```

- It always starts with the **keyword `def`** (for *define*)
- next after `def` goes the **name of the function** (the rules for naming functions are exactly the same as for naming variables)
- after the function name, there's a place for a pair of **parentheses** (they contain nothing here, but that will change soon)
- the line has to be ended with a **colon**
- the line directly after `def` begins the **function body** ‒ a couple (at least one) of necessarily **nested instructions**, which will be executed every time the function is invoked; note: the **function ends where the nesting ends**, so you have to be careful.

Our code contains the function definition now:

```
def message():

    print("Enter a value: ")

print("We start here.")

print("We end here.")

```

Note: we don't use the function at all ‒ there's no **invocation** of it inside the code.

When you run it, you see the following output:

```
We start here.
We end here.
```

**output**

This means that Python reads the function's definitions and remembers them, but won't launch any of them without your permission.

It tries to show you the whole process:

- when you **invoke** a function, Python remembers the place where it happened and *jumps* into the invoked function;
- the body of the function is then **executed**;
- reaching the end of the function forces Python to **return** to the place directly after the point of invocation.

**You mustn't invoke a function which is not known at the moment of invocation.**

Remember - Python reads your code from top to bottom. It's not going to look ahead in order to find a function you forgot to put in the right place ("right" means "before invocation".)

We've inserted an error into this code - can you see the difference?

```
print("We start here.")
message()
print("We end here.")

def message():
    print("Enter a value: ")

```

We've moved the function to the end of the code. Is Python able to find it when the execution reaches the invocation?

No, it isn't. The error message will read:

```
NameError: name 'message' is not defined
```

Don't try to force Python to look for functions you didn't deliver at the right time.

**You mustn't have a function and a variable of the same name**.

The following snippet is erroneous:

```
def message():
    print("Enter a value: ")

message = 1

```

Assigning a value to the name message causes Python to forget its previous role. The function named `message` becomes unavailable.

# **Key takeaways**

1. A **function** is a block of code that performs a specific task when the function is called (invoked). You can use functions to make your code reusable, better organized, and more readable. Functions can have parameters and return values.

2. There are at least four basic types of functions in Python:

- **built-in functions** which are an integral part of Python (such as the `print()` function). You can see a complete list of Python built-in functions at [https://docs.python.org/3/library/functions.html](https://docs.python.org/3/library/functions.html).
- the ones that come from **pre-installed modules** (you'll learn about them in the *Python Essentials 2* course)
- **user-defined functions** which are written by users for users - you can write your own functions and use them freely in your code,
- the `lambda` functions (you'll learn about them in the *Python Essentials 2* course.)

You can define your own function using the `def` keyword and the following syntax:

```
def your_function(optional parameters):
    # the body of the function

```

You can define a function which doesn't take any arguments, e.g.:

```
def message():    # defining a function
    print("Hello")    # body of the function

message()    # calling the function

```

You can define a function which takes arguments, too, just like the one-parameter function below:

```
def hello(name):    # defining a function
    print("Hello,", name)    # body of the function

name = input("Enter your name: ")

hello(name)    # calling the function

```

We'll tell you more about parametrized functions in the next section. Don't worry.

A parameter is actually a variable, but there are two important factors that make parameters different and special:

- **parameters exist only inside functions in which they have been defined**, and the only place where the parameter can be defined is a space between a pair of parentheses in the `def` statement;
- **assigning a value to the parameter is done at the time of the function's invocation**, by specifying the corresponding argument.

Don't forget:

- **parameters live inside functions** (this is their natural environment)
- **arguments exist outside functions**, and are carriers of values passed to corresponding parameters.

There is a clear and unambiguous frontier between these two worlds.

Remember: **specifying one or more parameters in a function's definition** is also a requirement, and you have to fulfil it during invocation. You must **provide as many arguments as there are defined parameters**.

The snippet illustrates the phenomenon:

```
def message(number):
    print("Enter a number:", number)

number = 1234
message(1)
print(number)

```

A situation like this activates a mechanism called **shadowing**:

- parameter `x` shadows any variable of the same name, but...
- ... only inside the function defining the parameter.

The parameter named `number` is a completely different entity from the variable named `number`.

This means that the snippet above will produce the following output:

```
Enter a number: 1
1234
```

**Positional parameter passing**

```bash
def introduction(first_name, last_name):
    print("Hello, my name is", first_name, last_name)

introduction("Luke", "Skywalker")
introduction("Jesse", "Quick")
introduction("Clark", "Kent")
```

**Keyword argument passing**

Python offers another convention for passing arguments, where **the meaning of the argument is dictated by its name**, not by its position - it's called **keyword argument passing**.

```bash
def introduction(first_name, last_name):
    print("Hello, my name is", first_name, last_name)

introduction(first_name = "James", last_name = "Bond")
introduction(last_name = "Skywalker", first_name = "Luke")

```

The concept is clear - the values passed to the parameters are preceded by the target parameters' names, followed by the `=` sign.

The position doesn't matter here - each argument's value knows its destination on the basis of the name used.

Of course, you **mustn't use a non-existent parameter name**.

The following snippet will cause a runtime error:

```
def introduction(first_name, last_name):
    print("Hello, my name is", first_name, last_name)

introduction(surname="Skywalker", first_name="Luke")

```

This is what Python will tell you:

```
TypeError: introduction() got an unexpected keyword argument 'surname'
```

# **Mixing positional and keyword arguments**

You can mix both fashions if you want - there is only one unbreakable rule: you have to put **positional arguments before keyword arguments**.

If you think for a moment, you'll certainly guess why.

To show you how it works, we'll use the following simple three-parameter function:

```
def adding(a, b, c):

    print(a, "+", b, "+", c, "=", a + b + c)
```

Its purpose is to evaluate and present the sum of all its arguments.

The function, when invoked in the following way:

```
adding(1, 2, 3)
```

will output:

```
1 + 2 + 3 = 6
```

**output**

It was - as you may suspect - a pure example of **positional argument passing**.

---

Of course, you can replace such an invocation with a purely keyword variant, like this:

```
adding(c = 1, a = 2, b = 3)
```

Our program will output a line like this:

```
2 + 3 + 1 = 6
```

**output**

Note the order of the values.

---

Let's try to mix both styles now.

Look at the function invocation below:

```
adding(3, c = 1, b = 2)
```

Let's analyze it:

- the argument (`3`) for the `a` parameter is passed using the positional way;
- the arguments for `c` and `b` are specified as keyword ones.

This is what you'll see in the console:

```
3 + 2 + 1 = 6
```

**output**

---

Be careful, and beware of mistakes. If you try to pass more than one value to one argument, all you'll get is a runtime error.

Look at the invocation below - it seems that we've tried to set `a` twice:

```
adding(3, a = 1, b = 2)
```

Python's response:

```
TypeError: adding() got multiple values for argument 'a'
```

**output**

Look at the snippet below. A code like this is fully correct, but it doesn't make much sense:

```
adding(4, 3, c = 2)
```

Everything is right, but leaving in just one keyword argument looks a bit weird - what do you think?

# **Parametrized functions - more details**

It happens at times that a particular parameter's values are in use more often than others. Such arguments may have their **default (predefined) values** taken into consideration when their corresponding arguments have been omitted.

They say that the most popular English last name is *Smith*. Let's try to take this into account.

# **Parametrized functions - more details**

It happens at times that a particular parameter's values are in use more often than others. Such arguments may have their **default (predefined) values** taken into consideration when their corresponding arguments have been omitted.

They say that the most popular English last name is *Smith*. Let's try to take this into account.

The default parameter's value is set using clear and pictorial syntax:

```
def introduction(first_name, last_name="Smith"):
    print("Hello, my name is", first_name, last_name)
```

You only have to extend the parameter's name with the `=` sign, followed by the default value.

Let's invoke the function as usual:

```
introduction("James", "Doe")
```

Can you guess the output of the program? Run it and check if you were right.

And? Everything looks the same, but when you invoke the function in a way that looks a bit suspicious at first sight, like this:

```
introduction("Henry")
```

or this:

```
introduction(first_name="William")
```

there will be no error, and both invocations will succeed, while the console will show the following output:

```
Hello, my name is Henry Smith
Hello, my name is William Smith
```

Test it.

---

You can go further if it's useful. Both parameters have their default values now, look at the code below:

```
def introduction(first_name="John", last_name="Smith"):

    print("Hello, my name is", first_name, last_name)

```

This makes the following invocation absolutely valid:

```
introduction()
```

And this is the expected output:

```
Hello, my name is John Smith
```

If you use one keyword argument, the remaining one will take the default value:

```
introduction(last_name="Hopkins")

```

The output is:

```
Hello, my name is John Hopkins
```

Test it.

Congratulations - you have just learned the basic ways of communicating with functions.

# **Key takeaways**

1. You can pass information to functions by using parameters. Your functions can have as many parameters as you need.

An example of a one-parameter function:

```
def hi(name):

    print("Hi,", name)

hi("Greg")

```

An example of a two-parameter function:

```
def hi_all(name_1, name_2):

    print("Hi,", name_2)

    print("Hi,", name_1)

hi_all("Sebastian", "Konrad")

```

An example of a three-parameter function:

```
def address(street, city, postal_code):

    print("Your address is:", street, "St.,", city, postal_code)

s = input("Street: ")

p_c = input("Postal Code: ")

c = input("City: ")

address(s, c, p_c)

```

2. You can pass arguments to a function using the following techniques:

- **positional argument passing** in which the order of arguments passed matters (Ex. 1),
- **keyword (named) argument passing** in which the order of arguments passed doesn't matter (Ex. 2),
- a mix of positional and keyword argument passing (Ex. 3).

```
Ex. 1

def subtra(a, b):

    print(a - b)

subtra(5, 2)    # outputs: 3

subtra(2, 5)    # outputs: -3

Ex. 2

def subtra(a, b):

    print(a - b)

subtra(a=5, b=2)    # outputs: 3

subtra(b=2, a=5)    # outputs: 3

Ex. 3

def subtra(a, b):

    print(a - b)

subtra(5, b=2)    # outputs: 3

subtra(5, 2)    # outputs: 3

```

It's important to remember that **positional arguments mustn't follow keyword arguments**. That's why if you try to run the following snippet:

```
def subtra(a, b):
    print(a - b)

subtra(5, b=2)    # outputs: 3
subtra(a=5, 2)    # Syntax Error
```

Python will not let you do it by signalling a `SyntaxError`.

## ******

```bash
def add_numbers(a, b=2, c):
    print(a + b + c)

add_numbers(a=1, c=3)

SyntaxError - a non-default argument (c) follows a default argument (b=2)
```

# **Effects and results: the return instruction**

All the previously presented functions have some kind of effect - they produce some text and send it to the console.

Of course, functions - like their mathematical siblings - may have results.

To get **functions to return a value** (but not only for this purpose) you use the `return` instruction.

This word gives you a full picture of its capabilities. Note: it's a Python **keyword**.

The `return` instruction has **two different variants** - let's consider them separately.

The first consists of the keyword itself, without anything following it.

When used inside a function, it causes the **immediate termination of the function's execution, and an instant return (hence the name) to the point of invocation**.

Note: if a function is not intended to produce a result, **using the `return` instruction is not obligatory** - it will be executed implicitly at the end of the function.

Anyway, you can use it to **terminate a function's activities on demand**, before the control reaches the function's last line.

Let's consider the following function:

```
def happy_new_year(wishes = True):

    print("Three...")

    print("Two...")

    print("One...")

    if not wishes:

    return

    print("Happy New Year!")
```

When invoked without any arguments:

```
happy_new_year()
```

The function causes a little noise - the output will look like this:

```
Three...
Two...
One...
Happy New Year!
```

Providing `False` as an argument:

```
happy_new_year(False)
```

will modify the function's behavior - the `return` instruction will cause its termination just before the wishes - this is the updated output:

```
Three...
Two...
One...
```

## **return with an expression**

The second `return` variant is **extended with an expression**:

```
def function():
    return expression

```

There are two consequences of using it:

- it causes the **immediate termination of the function's execution** (nothing new compared to the first variant)
- moreover, the function will **evaluate the expression's value and will return (hence the name once again) it as the function's result**.

Note, we're not being too polite here - the function returns a value, and we ignore it (we don't use it in any way):

```
def boring_function():

    print("'Boredom Mode' ON.")

    return 123

print("This lesson is interesting!")

boring_function()

print("This lesson is boring...")

```

The program produces the following output:

```
This lesson is interesting!
'Boredom Mode' ON.
This lesson is boring...
```

**output**

Is it punishable? Not at all.

The only disadvantage is that the result has been irretrievably lost.

Don't forget:

- you are always **allowed to ignore the function's result**, and be satisfied with the function's effect (if the function has any)
- if a function is intended to return a useful result, it must contain the second variant of the `return` instruction.

Wait a minute - does this mean that there are useless results, too? Yes - in some sense.

## Let us introduce you to a very curious value (to be honest, a none value) named `None`.

Its data doesn't represent any reasonable value - actually, it's not a value at all; hence, it **mustn't take part in any expressions**.

For example, a snippet like this:

```
print(None + 2)

```

will cause a runtime error, described by the following diagnostic message:

```
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

Note: `None` is a **keyword**.

Don't forget this: if a function doesn't return a certain value using a

```
return
```

expression clause, it is assumed that it

**implicitly returns `None`**

.

We can use the following code to check it:

```
print(strange_function(2))

print(strange_function(1))

```

This is what we see in the console:

```
True
None
```

**output**

Don't be surprised next time you see `None` as a function result - it may be the symptom of a subtle mistake inside the function.

```bash
def is_year_leap(year):
    if (year % 4 == 0 and year % 100!=0) or (year % 400==0) :
        return True
    else :
        return False

test_data = [1900, 2000, 2016, 1987]
test_results = [False, True, True, False]

for i in range(len(test_data)):
	yr = test_data[i]
	print(yr,"->",end="")
	result = is_year_leap(yr)
	if result == test_results[i]:
		print("OK")
	else:
		print("Failed")

```

**Leap Year** 

```
1900 ->OK
2000 ->OK
2016 ->OK
1987 ->OK
```

```bash
def is_year_leap(year):

    if (year % 4 == 0 and year % 100 !=0) or (year % 400 == 0):
        return True
    else:
        return False

def days_in_month(year, month):
    if month < 1 or month > 12:
        return None
    
    month_days=[31,28,31,30,31,30,31,31,30,31,30,31]
    
    if month ==2 and is_year_leap(year):
        return 29
    else:
        return month_days[month-1]
    

test_years = [1900, 2000, 2016, 1987]
test_months = [2, 2, 1, 11]
test_results = [28, 29, 31, 30]
for i in range(len(test_years)):
	yr = test_years[i]
	mo = test_months[i]
	print(yr, mo, "->", end="")
	result = days_in_month(yr, mo)
	if result == test_results[i]:
		print("OK")
	else:
		print("Failed")

```

```
1900 2 ->OK
2000 2 ->OK
2016 1 ->OK
1987 11 ->OK
```

```bash
def is_year_leap(year):
    
    if(year % 4 == 0 and year % 100 !=0) or (year % 400 ==0):
        return True
    else:
        return False

def days_in_month(year, month):
    if month < 1 or month > 12:
        return None
    
    month_days=[31,28,31,30,31,30,31,31,30,31,30,31]
    
    if month ==2 and is_year_leap(year):
        return 29
    else:
        return month_days[month-1]

def day_of_year(year, month, day):
    
    if year < 1 or month < 1 or month > 12:
        return None
    
    month_length = days_in_month(year,month)
    
    if month_length is None or day < 1 or day > month_length:
        return None
        
    total_days = 0
    
    for i in range(1,month):
        total_days += days_in_month(year,month)
    
    
    total_days +=day
    
    return total_days
    
    
        

print(day_of_year(2005, 2, 29))

```

## Important

```bash
def is_prime(num):
    
    if num <= 1 :
        return False
        
    for j in range(2, int(num**0.5)+1):
        if num % j == 0:
            return False
    
    return True 

for i in range(1, 20):
	if is_prime(i + 1):
			print(i + 1, end=" ")
print()

```

`2 3 5 7 11 13 17 19` 

```bash
def liters_100km_to_miles_gallon(liters):
    miles = 100000/1609.344
    gallon = liters/3.785411784
    
    return miles/gallon

def miles_gallon_to_liters_100km(miles):
    meters = miles * 1609.344
    return (3.785411784/meters) * 100000
    

print(liters_100km_to_miles_gallon(3.9))
print(liters_100km_to_miles_gallon(7.5))
print(liters_100km_to_miles_gallon(10.))
print(miles_gallon_to_liters_100km(60.3))
print(miles_gallon_to_liters_100km(31.4))
print(miles_gallon_to_liters_100km(23.5))

```

```
60.31143162393162
31.36194444444444
23.52145833333333
3.9007393587617467
7.490910297239915
10.009131205673757
```

**REVAMP**

# **Key takeaways**

1. You can use the `return` keyword to tell a function to return some value. The `return` statement exits the function, e.g.:

```
def multiply(a, b):

    return a * b

print(multiply(3, 4))    # outputs: 12

def multiply(a, b):

    return

print(multiply(3, 4))    # outputs: None
```

2. The result of a function can be easily assigned to a variable, e.g.:

```
def wishes():
    return "Happy Birthday!"

w = wishes()

print(w)    # outputs: Happy Birthday!

```

Look at the difference in output in the following two examples:

```
# Example 1

def wishes():

    print("My Wishes")

    return "Happy Birthday"

wishes()    # outputs: My Wishes

# Example 2

def wishes():

    print("My Wishes")

    return "Happy Birthday"

print(wishes())

# outputs: My Wishes

#          Happy Birthday

```

3. You can use a list as a function's argument, e.g.:

```
def hi_everybody(my_list):

    for name in my_list:

    print("Hi,", name)

hi_everybody(["Adam", "John", "Lucy"])
```

4. A list can be a function result, too, e.g.:

```
def create_list(n):

    my_list = []

    for i in range(n):

    my_list.append(i)

    return my_list

print(create_list(5))

```

# **Functions and scopes**

Let's start with a definition:

The **scope of a name** (e.g., a variable name) is the part of a code where the name is properly recognizable.

For example, the scope of a function's parameter is the function itself. The parameter is inaccessible outside the function.

Let's start by checking whether or not a variable created outside any function is visible inside the functions. In other words, does a variable's name propagate into a function's body?

Look at the code in the editor. Our guinea pig is there.

The result of the test is positive - the code outputs:

```
Do I know that variable? 1
1
```

**output**

The answer is: **a variable existing outside a function has a scope inside the functions' bodies**.

This rule has a very important exception. Let's try to find it.

Let's make a small change to the code:

```
def my_function():
    var = 2
    print("Do I know that variable?", var)

var = 1
my_function()
print(var)

```

The result has changed, too - the code produces a slightly different output now:

```
Do I know that variable? 2
1
```

**output**

What's happened?

- the `var` variable created inside the function is not the same as when defined outside it - it seems that there two different variables of the same name;
- moreover, the function's variable shadows the variable coming from the outside world.

We can make the previous rule more precise and adequate:

**A variable existing outside a function has a scope inside the functions' bodies, excluding those of them which define a variable of the same name.**

It also means that the **scope of a variable existing outside a function is supported only when getting its value** (reading). Assigning a value forces the creation of the function's own variable.

```bash
def my_function():
    print("Do I know that variable?", var) //only reading works
    var= var+1 //assignment fails.
    

var = 1
my_function()
print(var)
```

```
Traceback (most recent call last):
  File "main.py", line 9, in <module>
    my_function()
  File "main.py", line 2, in my_function
    print("Do I know that variable?", var)
UnboundLocalError: local variable 'var' referenced before assignment
```

Hopefully, you should now have arrived at the following question: does this mean that a function is not able to modify a variable defined outside it? This would create a lot of discomfort.

Fortunately, the answer is *no*.

There's a special Python method which can **extend a variable's scope in a way which includes the functions' bodies** (even if you want not only to read the values, but also to modify them).

Such an effect is caused by a keyword named `global`:

```
global name

global name1, name2, ...

```

Using this keyword inside a function with the name (or names separated with commas) of a variable(s), forces Python to refrain from creating a new variable inside the function - the one accessible from outside will be used instead.

In other words, this name becomes global (it has a **global scope**, and it doesn't matter whether it's the subject of read or assign).

# **How the function interacts with its arguments**

Now let's find out how the function interacts with its arguments.

The code in the editor should teach you something. As you can see, the function changes the value of its parameter. Does the change affect the argument?

Run the program and check.

The code's output is:

```
I got 1
I have 2
1
```

**output**

The conclusion is obvious - **changing the parameter's value doesn't propagate outside the function** (in any case, not when the variable is a scalar, like in the example).

This also means that a function receives the **argument's value**, not the argument itself. This is true for scalars.

Is it worth checking how it works with lists (do you recall the peculiarities of assigning list slices versus assigning lists as a whole?).

The following example will shed some light on the issue:

```
def my_function(my_list_1):

    print("Print #1:", my_list_1)

    print("Print #2:", my_list_2)

    my_list_1 = [0, 1]

    print("Print #3:", my_list_1)

    print("Print #4:", my_list_2)

my_list_2 = [2, 3]

my_function(my_list_2)

print("Print #5:", my_list_2)

```

The code's output is:

```
Print #1: [2, 3]
Print #2: [2, 3]
Print #3: [0, 1]
Print #4: [2, 3]
Print #5: [2, 3]

```

It seems that the former rule still works.

---

Finally, can you see the difference in the example below:

```
def my_function(my_list_1):

    print("Print #1:", my_list_1)

    print("Print #2:", my_list_2)

    del my_list_1[0]  # Pay attention to this line.

    print("Print #3:", my_list_1)

    print("Print #4:", my_list_2)

my_list_2 = [2, 3]

my_function(my_list_2)

print("Print #5:", my_list_2)

```

We don't change the value of the parameter `my_list_1` (we already know it will not affect the argument), but instead modify the list identified by it.

The output may be surprising. Run the code and check:

```
Print #1: [2, 3]
Print #2: [2, 3]
Print #3: [3]
Print #4: [3]
Print #5: [3]
```

Can you explain it?

Let's try:

- if the argument is a list, then changing the value of the corresponding parameter doesn't affect the list (remember: variables containing lists are stored in a different way than scalars),
- but if you change a list identified by the parameter (note: the list, not the parameter!), the list will reflect the change.

```bash
var = 2
print(var)    # outputs: 2

def return_var():
    global var
    var = 5
    return var

print(return_var())    # outputs: 5
print(var)    # outputs: 5
```

```bash
def bmi(weight, height):
    if weight<1 or height<=0:
        return None
    body_mass_index =  kg_lbs(weight) *  703 / metre_to_inches(height) ** 2
    return body_mass_index

def kg_lbs(kg):
    lbs = kg * 2.20462
    return lbs

def metre_to_inches(metre):
    foot = 3.28084* metre
    inches = foot*12
    return inches

print(bmi(52.5, 1.65))
print(bmi(83, 1.65))

```

```
19.281813965697218
30.483629698149887
```

```bash
def bmi(weight, height):
    return weight / height ** 2

print(bmi(52.5, 1.65))
```

```
19.283746556473833
27.732299776136855
```

Second, take a look at the way the **backslash** (`\`) symbol is used. If you use it in Python code and end a line with it, it will tell Python to continue the line of code in the next line of code.

This is our helper function, named `lb_to_kg`:

```
def lb_to_kg(lb):
    return lb * 0.45359237

print(lb_to_kg(1))

```

The result of the test invocation looks good:

```
0.45359237
```

**output**

And now it's time for feet and inches: `1 ft = 0.3048 m`, and `1 in = 2.54 cm = 0.0254 m`.

The function we've written is named `ft_and_inch_to_m`:

```
def ft_and_inch_to_m(ft, inch):
    return ft * 0.3048 + inch * 0.0254

print(ft_and_inch_to_m(1, 1))
```

The result of a quick test is:

```
0.3302
```

Note: we wanted to name the second parameter just `in`, not `inch`, but we couldn't. Do you know why?

`in` is a Python **keyword** - it cannot be used as a name.

Let's convert *six feet* into meters:

```
print(ft_and_inch_to_m(6, 0))

```

And this is the output:

```
1.8288000000000002
```

**output**

It's quite possible that sometimes you may want to use just feet without inches. Will Python help you? Of course it will.

We've modified the code a bit:

```
def ft_and_inch_to_m(ft, inch = 0.0):
    return ft * 0.3048 + inch * 0.0254

print(ft_and_inch_to_m(6))

```

Now the `inch` parameter has its default value equal to `0.0`.

The code produces the following output - this is what is expected:

```
1.8288000000000002
```

```bash
def ft_and_inch_to_m(ft, inch = 0.0):
    return ft * 0.3048 + inch * 0.0254

def lb_to_kg(lb):
    return lb * 0.45359237

def bmi(weight, height):
    if height < 1.0 or height > 2.5 or weight < 20 or weight > 200:
        return None
    
    return weight / height ** 2

print(bmi(weight = lb_to_kg(176), height = ft_and_inch_to_m(5, 7)))

```

the answer is:

```
27.565214082533313
```

```bash
def is_a_triangle(a, b, c):
    if a + b > c and b + c > a and c + a > b:
        return True
    else:
        return False

print(is_a_triangle(1, 1, 1))
print(is_a_triangle(1, 1, 3))

```

```bash
def is_a_triangle(a, b, c):
    return a + b > c and b + c > a and c + a > b

def is_a_right_triangle(a,b,c):
    if c > a and c > b :
        return c ** 2 == a ** 2 + b **2
    if a > b and a > c :
        return a **2 == b **2 + c ** 2
        

a = float(input('Enter the first side\'s length: '))
b = float(input('Enter the second side\'s length: '))
c = float(input('Enter the third side\'s length: '))

if is_a_triangle(a, b, c):
    print('Yes, it can be a triangle.')
    print('Checking for right angled triangle')
    
    print(is_a_right_triangle(a,b,c))
else:
    print('No, it can\'t be a triangle.')

```

Right Angled triangle

Area of traingle

```bash
def is_a_triangle(a, b, c):
    return a + b > c and b + c > a and c + a > b

def heron(a, b, c):
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5

def area_of_triangle(a, b, c):
    if not is_a_triangle(a, b, c):
        return None
    return heron(a, b, c)

print(area_of_triangle(1., 1., 2. ** .5))

#We try it with a right-angle triangle as a half of a square with one side equal to 1. This means that its area should be equal to 0.5.

#It's odd - the code produces the following output:

#0.49999999999999983

def is_a_triangle(a, b, c):
    return a + b > c and b + c > a and c + a > b

def heron(a,b,c):
    p = (a+b+c)/2
    return ((p*(p-a)*(p-b)*(p-c))**0.5)
    
a = float(input('Enter the first side\'s length: '))
b = float(input('Enter the second side\'s length: '))
c = float(input('Enter the third side\'s length: '))

def area_of_traingle(a,b,c):
    if not is_a_triangle(a,b,c):
        return None
    return heron(a,b,c)
    
print(area_of_traingle(a,b,c))

#output : 6.0
```

    

# **Some simple functions: factorials**

Another function we're about to write is **factorials**. Do you remember how a factorial is defined?

0! = 1 (yes! it's true)

1! = 1

2! = 1 * 2

3! = 1 * 2 * 3

4! = 1 * 2 * 3 * 4

:

:

n! = 1 * 2 * 3 * 4 * ... * n-1 * n

It's marked with an **exclamation mark**, and is equal to the **product** of all natural numbers from one up to its argument.

```bash
def factorial(n):
    print(f"factorial of {n} is",end=" ")
    if n < 0:
        return None
    if n < 2:
        return 1
    
    product = 1
    
    for i in range(2,n+1):
        product *=i
        
    return product
    
print(factorial(6))
print(factorial(5))
```

```
factorial of 6 is 720
factorial of 5 is 120
```

```bash

def fib(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    
    elem_1 = elem_2 = 1
    
    for i in range(3,n+1):
        sum = elem_1 + elem_2
        elem_1 , elem_2 = elem_2, sum
    return sum

for n in range(1,10):
    
    print(f"fib{n} is {fib(n)}")
```

```
fib1 is 1
fib2 is 1
fib3 is 2
fib4 is 3
fib5 is 5
fib6 is 8
fib7 is 13
fib8 is 21
fib9 is 34
```

**Some simple functions: recursion**

In this field, recursion is a **technique where a function invokes itself**.

These two cases seem to be the best to illustrate the phenomenon - factorials and Fibonacci numbers. Especially the latter.

**The Fibonacci numbers definition is a clear example of recursion**. We already told you that:

**Fibi = Fibi-1 + Fibi-2**

```bash
def fib(n):
    if n < 1:
        return None
    if n < 3:
        return 1
    return fib(n - 1) + fib(n - 2)

```

fib(6)
├── fib(5)
│   ├── fib(4)
│   │   ├── fib(3)
│   │   │   ├── fib(2) → 1
│   │   │   └── fib(1) → 1
│   │   │       fib(3) = 2
│   │   └── fib(2) → 1
│   │       fib(4) = 3
│   └── fib(3)
│       ├── fib(2) → 1
│       └── fib(1) → 1
│           fib(3) = 2
│       fib(5) = 5
└── fib(4)
├── fib(3)
│   ├── fib(2) → 1
│   └── fib(1) → 1
│       fib(3) = 2
└── fib(2) → 1
fib(4) = 3

fib(6) = 5 + 3 = 8

```bash
def factorial_function(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * factorial_function(n - 1)

```

Our short *functional* journey is almost over. The next section will take care of two curious Python data types: tuples and dictionaries.

# **Key takeaways**

1. A function can call other functions or even itself. When a function calls itself, this situation is known as **recursion**, and the function which calls itself and contains a specified termination condition (i.e., the base case - a condition which doesn't tell the function to make any further calls to that function) is called a **recursive** function.

2. You can use recursive functions in Python to write **clean, elegant code, and divide it into smaller, organized chunks**. On the other hand, you need to be very careful as it might be **easy to make a mistake and create a function which never terminates**. You also need to remember that **recursive calls consume a lot of memory**, and therefore may sometimes be inefficient.

When using recursion, you need to take all its advantages and disadvantages into consideration.

```
def factorial(n):
    return n * factorial(n - 1)

print(factorial(4))

```

Check

The factorial function has no termination condition (no base case) so Python will raise an exception (`RecursionError: maximum recursion depth exceeded`)

# **Sequence types and mutability**

Before we start talking about **tuples** and **dictionaries**, we have to introduce two important concepts: **sequence types** and **mutability**.

A **sequence type is a type of data in Python which is able to store more than one value (or less than one, as a sequence may be empty), and these values can be sequentially (hence the name) browsed**, element by element.

As the `for` loop is a tool especially designed to iterate through sequences, we can express the definition as: **a sequence is data which can be scanned by the `for` loop**.

You've encountered one Python sequence so far - the list. The list is a classic example of a Python sequence, although there are some other sequences worth mentioning, and we're going to present them to you now.

The second notion - **mutability** - is a property of any of Python's data that describes its readiness to be freely changed during program execution. There are two kinds of Python data: **mutable** and **immutable**.

**Mutable data can be freely updated at any time** - we call such an operation in situ.

*In situ* is a Latin phrase that translates as literally *in position*. For example, the following instruction modifies the data in situ:

list.append(1)

**Immutable data cannot be modified in this way**.

Imagine that a list can only be assigned and read over. You would be able neither to append an element to it, nor remove any element from it. This means that appending an element to the end of the list would require the recreation of the list from scratch.

You would have to build a completely new list, consisting of the all elements of the already existing list, plus the new element.

The data type we want to tell you about now is a **tuple**. **A tuple is an immutable sequence type**. It can behave like a list, but it mustn't be modified in situ.

## **What is a tuple?**

The first and the clearest distinction between lists and tuples is the syntax used to create them - **tuples prefer to use parenthesis**, whereas lists like to see brackets, although it's also **possible to create a tuple just from a set of values separated by commas**.

Look at the example:

```
tuple_1 = (1, 2, 4, 8)

tuple_2 = 1., .5, .25, .125

```

There are two tuples, both containing **four elements**.

Let's print them:

```
tuple_1 = (1, 2, 4, 8)

tuple_2 = 1., .5, .25, .125

print(tuple_1)

print(tuple_2)

```

This is what you should see in the console:

```
(1, 2, 4, 8)
(1.0, 0.5, 0.25, 0.125)
```

**output**

Note: **each tuple element may be of a different type** (floating-point, integer, or any other not-as-yet-introduced kind of data).

## **How to create a tuple?**

It is possible to create an empty tuple - parentheses are required then:

```
empty_tuple = ()

```

If you want to create a **one-element tuple**, you have to take into consideration the fact that, due to syntax reasons (a tuple has to be distinguishable from an ordinary, single value), you must end the value with a comma:

```
one_element_tuple_1 = (1, )
one_element_tuple_2 = 1.,

```

Removing the commas won't spoil the program in any syntactical sense, but you will instead get two single variables, not tuples.

The similarities may be misleading - **don't try to modify a tuple's contents**! It's not a list!

All of these instructions (except the topmost one) will cause a runtime error:

```
my_tuple = (1, 10, 100, 1000)

my_tuple.append(10000)
del my_tuple[0]
my_tuple[1] = -10

```

This is the message that Python will give you in the console window:

```
AttributeError: 'tuple' object has no attribute 'append'
```

What else can tuples do for you?

- the `len()` function accepts tuples, and returns the number of elements contained inside;
- the `+` operator can join tuples together (we've shown you this already)
- the  operator can multiply tuples, just like lists;
- the `in` and `not in` operators work in the same way as in lists.

```bash
my_tuple = (1, 10, 100)

t1 = my_tuple + (1000, 10000)
t2 = my_tuple * 3

print(len(t2))
print(t1)
print(t2)
print(10 in my_tuple)
print(-10 not in my_tuple)

```

Output : 

```
9
(1, 10, 100, 1000, 10000)
(1, 10, 100, 1, 10, 100, 1, 10, 100)
True
True
```

One of the most useful tuple properties is their ability to **appear on the left side of the assignment operator**. You saw this phenomenon some time ago, when it was necessary to find an elegant tool to swap two variables' values.

Take a look at the snippet below:

```
var = 123

t1 = (1, )

t2 = (2, )

t3 = (3, var)

t1, t2, t3 = t2, t3, t1

print(t1, t2, t3)

```

It shows three tuples interacting - in effect, the values stored in them "circulate" - `t1` becomes `t2`, `t2` becomes `t3`, and `t3` becomes `t1`.

Note: the example presents one more important fact: a **tuple's elements can be variables**, not only literals. Moreover, they can be expressions if they're on the right side of the assignment operator.

# **What is a dictionary?**

The **dictionary** is another Python data structure. It's **not a sequence** type (but can be easily adapted to sequence processing) and it is **mutable**.

To explain what the Python dictionary actually is, it is important to understand that it is literally a dictionary.

In Python's world, the word you look for is named a `key`. The word you get from the dictionary is called a `value`.

This means that a dictionary is a set of **key-value** pairs. Note:

- each key must be **unique** - it's not possible to have more than one key of the same value;
- a key may be **any immutable type of object**: it can be a number (integer or float), or even a string, but not a list;
- a dictionary is not a list - a list contains a set of numbered values, while a **dictionary holds pairs of values**;
- the `len()` function works for dictionaries, too - it returns the numbers of key-value elements in the dictionary;
- a dictionary is a **one-way tool** - if you have an English-French dictionary, you can look for French equivalents of English terms, but not vice versa.

Now we can show you some working examples.

## **How to make a dictionary?**

If you want to assign some initial pairs to a dictionary, you should use the following syntax:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

phone_numbers = {'boss': 5551234567, 'Suzy': 22657854310}

empty_dictionary = {}

print(dictionary)

print(phone_numbers)

print(empty_dictionary)

```

In the first example, the dictionary uses keys and values which are both strings. In the second one, the keys are strings, but the values are integers. The reverse layout (keys → numbers, values → strings) is also possible, as well as number-number combination.

The list of pairs is **surrounded by curly braces**, while the pairs themselves are **separated by commas**, and the **keys and values by colons**.

The first of our dictionaries is a very simple English-French dictionary. The second - a very tiny telephone directory.

The empty dictionaries are constructed by an **empty pair of curly braces** - nothing unusual.

The dictionary as a whole can be printed with a single `print()` invocation. The snippet **may** produce the following output:

```
{'dog': 'chien', 'horse': 'cheval', 'cat': 'chat'}
{'Suzy': 5557654321, 'boss': 5551234567}
{}
```

**output**

Have you noticed anything surprising? The order of the printed pairs is different than in the initial assignment. What does that mean?

First of all, it's a confirmation that **dictionaries are not lists** - they don't preserve the order of their data, as the order is completely meaningless (unlike in real, paper dictionaries). The order in which a dictionary **stores its data is completely out of your control**, and your expectations. That's normal. (*)

NOTE

(*) In Python 3.6x dictionaries have become **ordered** collections by default. Your results may vary depending on what Python version you're using.

If you want to get any of the values, you have to deliver a valid key value:

```
print(dictionary['cat'])

print(phone_numbers['Suzy'])

```

Getting a dictionary's value resembles indexing, especially thanks to the brackets surrounding the key's value.

Note:

- if the key is a string, you have to specify it as a string;
- **keys are case-sensitive**: `'Suzy'` is something different from `'suzy'`.

And now the most important news: you **mustn't use a non-existent key**. Trying something like this:

```
print(phone_numbers['president'])

```

will cause a runtime error.

Fortunately, there's a simple way to avoid such a situation. The `in` operator, together with its companion, `not in`, can salvage this situation.

The following code safely searches for some French words:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

words = ['cat', 'lion', 'horse']

for word in words:

    if word in dictionary:

    print(word, "->", dictionary[word])

    else:

    print(word, "is not in dictionary")

```

The code's output looks as follows:

```
cat -> chat
lion is not in dictionary
horse -> cheval
```

NOTE

When you write a big or lengthy expression, it may be a good idea to keep it vertically aligned. This is how you can make your code more readable and more programmer-friendly, e.g.:

```
# Example 1:

dictionary = {

  "cat": "chat",

  "dog": "chien",

  "horse": "cheval"

  }

# Example 2:

phone_numbers = {'boss': 5551234567,

 'Suzy': 22657854310

     }

```

## This kind of formatting is called a **hanging indent**.

# **How to use a dictionary: the keys()**

Can dictionaries be **browsed** using the `for` loop, like lists or tuples?

No and yes.

No, because a dictionary is **not a sequence type** - the `for` loop is useless with it.

Yes, because there are simple and very effective tools that can **adapt any dictionary to the `for` loop requirements** (in other words, building an intermediate link between the dictionary and a temporary sequence entity).

The first of them is a method named `keys()`, possessed by each dictionary. The method **returns an iterable object consisting of all the keys gathered within the dictionary**. Having a group of keys enables you to access the whole dictionary in an easy and handy way.

Just like here:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

for key in dictionary.keys():
    print(key, "->", dictionary[key]

```

The code's output looks as follows:

```
horse -> cheval
dog -> chien
cat -> chat
```

**output**

## **The sorted() function**

Do you want it **sorted**? Just enrich the `for` loop to get such a form:

```
for key in sorted(dictionary.keys()):

```

The `sorted()` function will do its best - the output will look like this:

```
cat -> chat
dog -> chien
horse -> cheval
```

# **How to use a dictionary: The items() and values() methods**

Another way is based on using a dictionary's method named `items()`. The method **returns tuples** (this is the first example where tuples are something more than just an example of themselves) **where each tuple is a key-value pair**.

This is how it works:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

for english, french in dictionary.items():
    print(english, "->", french)

```

Note the way in which the tuple has been used as a `for` loop variable.

The example prints:

```
cat -> chat
dog -> chien
horse -> cheval
```

**output**

There is also a method named `values()`, which works similarly to `keys()`, but **returns values**.

Here is a simple example:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

for french in dictionary.values():
    print(french)

```

As the dictionary is not able to automatically find a key for a given value, the role of this method is rather limited.

Here is the expected output:

```
cheval
chien
chat
```

# **How to use a dictionary: modifying and adding values**

Assigning a new value to an existing key is simple - as dictionaries are fully **mutable**, there are no obstacles to modifying them.

We're going to replace the value `"chat"` with `"minou"`, which is not very accurate, but it will work well with our example.

Look:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

dictionary['cat'] = 'minou'
print(dictionary)

```

The output is:

```
{'cat': 'minou', 'dog': 'chien', 'horse': 'cheval'}
```

**output**

## **Adding a new key**

Adding a new key-value pair to a dictionary is as simple as changing a value - you only have to assign a value to a new, **previously non-existent key**.

Note: this is very different behavior compared to lists, which don't allow you to assign values to non-existing indices.

Let's add a new pair of words to the dictionary - a bit weird, but still valid:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

dictionary['swan'] = 'cygne'
print(dictionary)

```

The example outputs:

```
{'cat': 'chat', 'dog': 'chien', 'horse': 'cheval', 'swan': 'cygne'}
```

**output**

**EXTRA**

You can also insert an item to a dictionary by using the `update()` method, e.g.:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

dictionary.update({"duck": "canard"})
print(dictionary)

```

## **Removing a key**

Can you guess how to remove a key from a dictionary?

Note: removing a key will always cause the **removal of the associated value**. **Values cannot exist without their keys**.

This is done with the `del` instruction.

Here's the example:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

del dictionary['dog']
print(dictionary)

```

Note: **removing a non-existing key causes an error**.

The example outputs:

```
{'cat': 'chat', 'horse': 'cheval'}
```

**output**

**EXTRA**

To remove the last item in a dictionary, you can use the `popitem()` method:

```
dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

dictionary.popitem()
print(dictionary)    # outputs: {'cat': 'chat', 'dog': 'chien'}

```

In the older versions of Python, i.e., before 3.6.7, the `popitem()` method removes a random item from a dictionary.

# **Tuples and dictionaries can work together**

We've prepared a simple example, showing how tuples and dictionaries can work together.

Let's imagine the following problem:

- you need a program to evaluate the students' average scores;
- the program should ask for the student's name, followed by her/his single score;
- the names may be entered in any order;
- entering an empty name finishes the inputting of the data (note 1: entering an empty score will raise the ValueError exception, but don't worry about that now, you'll see how to handle such cases when we talk about exceptions in the second part of the Python Essentials course series)
- a list of all names, together with the evaluated average score, should be then emitted.

Look at the code in the editor. This is how to do it.

Now, let's analyze it line by line:

- **line 1**: create an empty dictionary for the input data; the student's name is used as a key, while all the associated scores are stored in a tuple (the tuple may be a dictionary value - that's not a problem at all)
- **line 3**: enter an "infinite" loop (don't worry, it'll break at the right moment)
- **line 4**: read the student's name here;
- **line 5-6**: if the name is an empty string (), leave the loop;
- **line 8**: ask for one of the student's scores (an integer from the range 0-10)
- **line 9-10**: if the score entered is not within the range from 0 to 10, leave the loop;
- **line 12-13**: if the student's name is already in the dictionary, lengthen the associated tuple with the new score (note the += operator)
- **line 14-15**: if this is a new student (unknown to the dictionary), create a new entry - its value is a one-element tuple containing the entered score;
- **line 17**: iterate through the sorted students' names;
- **line 18-19**: initialize the data needed to evaluate the average (sum and counter)
- **line 20-22**: we iterate through the tuple, taking all the subsequent scores and updating the sum, together with the counter;
- **line 23**: evaluate and print the student's name and average score.

This is a record of the conversation we had with our program:

```
Enter the student's name: Bob
Enter the student's score (0-10): 7
Enter the student's name: Andy
Enter the student's score (0-10): 3
Enter the student's name: Bob
Enter the student's score (0-10): 2
Enter the student's name: Andy
Enter the student's score (0-10): 10
Enter the student's name: Andy
Enter the student's score (0-10): 3
Enter the student's name: Bob
Enter the student's score (0-10): 9
Enter the student's name:
Andy : 5.333333333333333
Bob : 6.0
```

```bash
school_class = {}

while True:
    name = input("Enter the student's name: ")
    if name == '':
        break
    
    score = int(input("Enter the student's score (0-10): "))
    if score not in range(0, 11):
	    break
    
    if name in school_class:
        school_class[name] += (score,)
    else:
        school_class[name] = (score,)
        
for name in sorted(school_class.keys()):
    adding = 0
    counter = 0
    for score in school_class[name]:
        adding += score
        counter += 1
    print(name, ":", adding / counter)

```

# **Key takeaways: tuples**

1. **Tuples** are ordered and unchangeable (immutable) collections of data. They can be thought of as immutable lists. They are written in round brackets:

```
my_tuple = (1, 2, True, "a string", (3, 4), [5, 6], None)

print(my_tuple)

my_list = [1, 2, True, "a string", (3, 4), [5, 6], None]

print(my_list)

```

Each tuple element may be of a different type (i.e., integers, strings, booleans, etc.). What is more, tuples can contain other tuples or lists (and the other way round).

2. You can create an empty tuple like this:

```
empty_tuple = ()
print(type(empty_tuple))    # outputs: <class 'tuple'>
```

3. A one-element tuple may be created as follows:

```
one_elem_tuple_1 = ("one", )    # Brackets and a comma.

one_elem_tuple_2 = "one",       # No brackets, just a comma.

```

If you remove the comma, you will tell Python to create a **variable**, not a tuple:

```
my_tuple_1 = 1,

print(type(my_tuple_1))    # outputs: <class 'tuple'>

my_tuple_2 = 1             # This is not a tuple.

print(type(my_tuple_2))    # outputs: <class 'int'>

```

4. You can access tuple elements by indexing them:

```
my_tuple = (1, 2.0, "string", [3, 4], (5, ), True)

print(my_tuple[3])    # outputs: [3, 4]

```

5. Tuples are **immutable**, which means you cannot change their elements (you cannot append tuples, or modify, or remove tuple elements). The following snippet will cause an exception:

```
my_tuple = (1, 2.0, "string", [3, 4], (5, ), True)

my_tuple[2] = "guitar"    # The TypeError exception will be raised.

```

However, you can delete a tuple as a whole:

`my_tuple = 1, 2, 3,`

`del my_tuple`

`print(my_tuple)    # NameError: name 'my_tuple' is not defined`

6. You can loop through a tuple elements (Example 1), check if a specific element is (not)present in a tuple (Example 2), use the `len()` function to check how many elements there are in a tuple (Example 3), or even join/multiply tuples (Example 4):

```
# Example 1

tuple_1 = (1, 2, 3)

for elem in tuple_1:

    print(elem)

# Example 2

tuple_2 = (1, 2, 3, 4)

print(5 in tuple_2)

print(5 not in tuple_2)

# Example 3

tuple_3 = (1, 2, 3, 5)

print(len(tuple_3))

# Example 4

tuple_4 = tuple_1 + tuple_2

tuple_5 = tuple_3 * 2

print(tuple_4)

print(tuple_5)

```

**EXTRA**

You can also create a tuple using a Python built-in function called `tuple()`. This is particularly useful when you want to convert a certain iterable (e.g., a list, range, string, etc.) to a tuple:

```
my_tuple = tuple((1, 2, "string"))

print(my_tuple)

my_list = [2, 4, 6]

print(my_list)    # outputs: [2, 4, 6]

print(type(my_list))    # outputs: <class 'list'>

tup = tuple(my_list)

print(tup)    # outputs: (2, 4, 6)

print(type(tup))    # outputs: <class 'tuple'>

```

By the same fashion, when you want to convert an iterable to a list, you can use a Python built-in function called `list()`:

```
tup = 1, 2, 3,

my_list = list(tup)

print(type(my_list))    # outputs: <class 'list'>

```

# **Key takeaways: dictionaries**

1. Dictionaries are unordered*****, changeable (mutable), and indexed collections of data. (*****In Python 3.6x dictionaries have become ordered by default.

Each dictionary is a set of *key: value* pairs. You can create it by using the following syntax:

```
my_dictionary = {

    key1: value1,

    key2: value2,

    key3: value3,

    }

```

2. If you want to access a dictionary item, you can do so by making a reference to its key inside a pair of square brackets (ex. 1) or by using the `get()` method (ex. 2):

```
pol_eng_dictionary = {

    "kwiat": "flower",

    "woda": "water",

    "gleba": "soil"

    }

item_1 = pol_eng_dictionary["gleba"]    # ex. 1

print(item_1)    # outputs: soil

item_2 = pol_eng_dictionary.get("woda")

print(item_2)    # outputs: water

```

3. If you want to change the value associated with a specific key, you can do so by referring to the item's key name in the following way:

```
pol_eng_dictionary = {

    "zamek": "castle",

    "woda": "water",

    "gleba": "soil"

    }

pol_eng_dictionary["zamek"] = "lock"

item = pol_eng_dictionary["zamek"]

print(item)  # outputs: lock

```

4. To add or remove a key (and the associated value), use the following syntax:

```
phonebook = {}    # an empty dictionary

phonebook["Adam"] = 3456783958    # create/add a key-value pair

print(phonebook)    # outputs: {'Adam': 3456783958}

del phonebook["Adam"]

print(phonebook)    # outputs: {}

```

You can also insert an item to a dictionary by using the `update()` method, and remove the last element by using the `popitem()` method, e.g.:

```
pol_eng_dictionary = {"kwiat": "flower"}

pol_eng_dictionary.update({"gleba": "soil"})

print(pol_eng_dictionary)    # outputs: {'kwiat': 'flower', 'gleba': 'soil'}

pol_eng_dictionary.popitem()

print(pol_eng_dictionary)    # outputs: {'kwiat': 'flower'}

```

5. You can use the `for` loop to loop through a dictionary, e.g.:

```
pol_eng_dictionary = {

    "zamek": "castle",

    "woda": "water",

    "gleba": "soil"

    }

for item in pol_eng_dictionary:

    print(item)

# outputs: zamek

#          woda

#          gleba

```

6. If you want to loop through a dictionary's keys and values, you can use the `items()` method, e.g.:

```
pol_eng_dictionary = {

    "zamek": "castle",

    "woda": "water",

    "gleba": "soil"

    }

for key, value in pol_eng_dictionary.items():

    print("Pol/Eng ->", key, ":", value)

```

7. To check if a given key exists in a dictionary, you can use the `in` keyword:

```
pol_eng_dictionary = {

    "zamek": "castle",

    "woda": "water",

    "gleba": "soil"

    }

if "zamek" in pol_eng_dictionary:

    print("Yes")

else:

    print("No")

```

8. You can use the `del` keyword to remove a specific item, or delete a dictionary. To remove all the dictionary's items, you need to use the `clear()` method:

```
pol_eng_dictionary = {

    "zamek": "castle",

    "woda": "water",

    "gleba": "soil"

    }

print(len(pol_eng_dictionary))    # outputs: 3

del pol_eng_dictionary["zamek"]    # remove an item

print(len(pol_eng_dictionary))    # outputs: 2

pol_eng_dictionary.clear()   # removes all the items

print(len(pol_eng_dictionary))    # outputs: 0

del pol_eng_dictionary    # removes the dictionary

```

9. To copy a dictionary, use the `copy()` method:

```
pol_eng_dictionary = {

    "zamek": "castle",

    "woda": "water",

    "gleba": "soil"

    }

copy_dictionary = pol_eng_dictionary.copy()

```

What is the output of the following snippet?

```
tup = 1, 2, 3
a, b, c = tup

print(a * b * c)

```

Check

The program will print `6` to the screen. The `tup` tuple elements have been "unpacked" in the `a`, `b`, and `c` variables.

Complete the code to correctly use the `count()` method to find the number of duplicates of `2` in the following tuple.

```
tup = 1, 2, 3, 2, 4, 5, 6, 2, 7, 2, 8, 9
duplicates = # Write your code here.

print(duplicates)    # outputs: 4

```

Check

`tup = 1, 2, 3, 2, 4, 5, 6, 2, 7, 2, 8, 9
duplicates = tup.count(2)

print(duplicates)    # outputs: 4`

Write a program that will "glue" the two dictionaries (`d1` and `d2`) together and create a new one (`d3`).

```
d1 = {'Adam Smith': 'A', 'Judy Paxton': 'B+'}
d2 = {'Mary Louis': 'A', 'Patrick White': 'C'}
d3 = {}

for item in (d1, d2):
    # Write your code here.

print(d3)

```

Check

Sample solution:

`d1 = {'Adam Smith': 'A', 'Judy Paxton': 'B+'}
d2 = {'Mary Louis': 'A', 'Patrick White': 'C'}
d3 = {}

for item in (d1, d2):
    d3.update(item)

print(d3)`

**Errors – the developer's daily bread**

Paradoxically, accepting this difficult truth can make you a better programmer and may improve your code quality.

# **Errors in data vs. errors in code**

Dealing with programming errors has (at least) two sides. The one appears when you get into trouble because your – apparently correct – code is fed with bad data. For example, you expect the code will input an integer value, but your careless user enters some random letters instead.

It may happen that your code will be terminated then, and the user will be left alone with a terse and ambiguous error message on the screen. The user will be unsatisfied, and you should be unsatisfied, too.

We're going to show you how to protect your code from this kind of failure and how not to provoke the user's anger.

The other side of dealing with programming errors reveals itself when undesirable code behavior is caused by mistakes you made when you were writing your program. This kind of error is commonly called a “bug”, which is a manifestation of a well-established belief that if a program works badly, it must be caused by malicious bugs which live inside the computer hardware and cause short circuits or other interference.

This idea is not as mad as it may look – such incidents were common in times when computers occupied large halls, consumed kilowatts of electricity, and produced enormous amounts of heat. Fortunately or not, these times are gone forever and the only bugs which can spoil your code are those you sowed in the code yourself. Therefore, we will try to show you how to find and eliminate your bugs, in other words, how to debug your code.

# **When data is not what it should be**

Let's write a piece of extremely trivial code – it will read a natural number (a non-negative integer) and print its reciprocal. In this way, `2` will turn into `0.5` (1/2) and `4` into `0.25` (1/4). Here’s the program:

Is there anything that can go wrong with it? The code is so brief and so compact that it doesn't seem like we’ll find any trouble there.

It seems that you already know where we are going. Yes, you're right – entering data that is not an integer (which also includes entering nothing at all) will completely ruin the program execution. This is what the code's user will see:

```
Traceback (most recent call last):
  File "code.py", line 1, in
    value = int(input('Enter a natural number: '))
ValueError: invalid literal for int() with base 10: ''

```

**output**

All the lines Python shows you are meaningful and important, but the last line seems to be the most valuable. The first word in the line is the name of the **exception** which causes your code to stop. It's `ValueError` here. The rest of the line is just a brief explanation which more precisely specifies the cause of the occurred exception.

How do you deal with it? How do you protect your code from termination, the user from disappointment, and yourself from the user's dissatisfaction?

The very first thought that can come to your mind is to check if the data provided by the user is valid and to refuse to cooperate if the data is incorrect. In this case, the check can rely on the fact that we expect the input string to contain digits only.

You should already be able to implement this check and write it yourself, shouldn’t you? It is also possible to check if the `value` variable's type is an `int` (Python has a special means for these kinds of checks – it's an operator named `is`. The check itself may look like this:

```
type(value) is int
```

and evaluates to `true` if the current value variable's type is `int`.

Please forgive us if we don't spend any more time on it now – you will find more detailed explanations of the `is` operator in a course module devoted to Object-Oriented Programming.

You may be surprised to learn that we don't want you to do any preliminary data validation. Why? Because this is not the way Python recommends. Really.

*"Okay,"* you may say now, *'but how should I beg for forgiveness when the program is terminated and there is nothing left that can be done?"* This is where the **exception** comes on the scene.

• first, starting with the `try` keyword – this is the place where you put the code you suspect is risky and may be terminated in case of error; note: this kind of error is called an **exception**, while the exception occurrence is called **raising** – we can say that an exception is (or was) raised;

- first, starting with the `try` keyword – this is the place where you put the code you suspect is risky and may be terminated in case of error; note: this kind of error is called an **exception**, while the exception occurrence is called **raising** – we can say that an exception is (or was) raised;
- second, the part of the code starting with the `except` keyword is designed to handle the exception; it's up to you what you want to do here: you can clean up the mess or you can just sweep the problem under the carpet (although we would prefer the first solution).

So, we could say that these two blocks work like this:

- the `try` keyword marks the place where you try to do something without permission;
- the `except` keyword starts a location where you can show off your apology talents.

# **The exception proves the rule**

Let's rewrite the code to adopt the Python approach to life:

Let us summarize what we talked about:

- any part of the code placed between `try` and `except` is executed in a very special way – any error which occurs here **won't terminate program execution**. Instead, the control will immediately jump to the first line situated after the `except` keyword, and no other part of the `try` branch is executed;
- the code in the `except` branch is activated only when an exception has been encountered inside the `try` block. There is no way to get there by any other means;
- when either the `try` block or the `except` block is executed successfully, the control returns to the normal path of execution, and any code located beyond in the source file is executed as if nothing happened.

Now we want to ask you an innocent question: is `ValueError` the only way the control could fall into the `except` branch?

```bash
try:
    value = int(input('Enter a natural number: '))
    print('The reciprocal of', value, 'is', 1/value)        
except:
    print('I do not know what to do.')
```

## **Two exceptions after one *try***

Look at the code in the editor. As you can see, we've just introduced the second `except` branch. This is not the only difference – note that both branches have exception **names** specified. In this variant, each of the expected exceptions has its own way of handling the error, but it must be emphasized that **only one** of all branches can intercept the control – **if one of the branches is executed, all the other branches remain idle**.

Additionally, the number of `except` branches is not limited – you can specify as many or as few of them as you need, but don't forget that **none of the exceptions can be specified more than once**.

```bash
try:
    value = int(input('Enter a natural number: '))
    print('The reciprocal of', value, 'is', 1/value)        
except ValueError:
    print('I do not know what to do.')    
except ZeroDivisionError:
    print('Division by zero is not allowed in our Universe.') 
except:
    print('Something strange has happened here... Sorry!')
```

# **The default exception and how to use it**

The code has changed again – can you see the difference?

We've added a third `except` branch, but this time it **has no exception name specified** – we can say it's **anonymous** or (what is closer to its actual role) it's the **default**. You can expect that when an exception is raised and there is no `except` branch dedicated to this exception, it will be handled by the default branch.

**Note:**

The default `except` branch must be the last `except` branch. Always!

# **Some useful exceptions**

Let’s discuss in more detail some useful (or rather, the most common) exceptions you may experience.

## **ZeroDivisionError**

This appears when you try to force Python to perform any operation which provokes division in which the divider is zero, or is indistinguishable from zero. Note that there is more than one Python operator which may cause this exception to raise. Can you guess them all?

Yes, they are: `/`, `//`, and `%`.

## **ValueError**

Expect this exception when you're dealing with values which may be inappropriately used in some context. In general, this exception is raised when a function (like `int()` or `float()`) receives an argument of a proper type, but its value is unacceptable.

## **TypeError**

This exception shows up when you try to apply a data whose type cannot be accepted in the current context. Look at the example:

```
short_list = [1]

one_value = short_list[0.5]

```

You're not allowed to use a float value as a list index (the same rule applies to tuples, too). `TypeError` is an adequate name to describe the problem, and an adequate exception to raise.

## **AttributeError**

This exception arrives – among other occasions – when you try to activate a method which doesn't exist in an item you're dealing with. For example:

```
short_list = [1]

short_list.append(2)

short_list.depend(3)

```

The third line of our example attempts to make use of a method which isn’t contained in the lists. This is the place where `AttributeError` is raised.

## **SyntaxError**

This exception is raised when the control reaches a line of code which violates Python's grammar. It may sound strange, but some errors of this kind cannot be identified without first running the code. This kind of behavior is typical of interpreted languages – the interpreter always works in a hurry and has no time to scan the whole source code. It is content with checking the code which is currently being run. An example of such a category of issues will be presented very soon.

It's a bad idea to handle this exception in your programs. You should produce code that is free of syntax errors, instead of masking the faults you’ve caused.

Now we want to tell you about the second side of the never-ending struggle with errors – the inevitable destiny of a developer's life. As you are not able to avoid making bugs in your code, you must always be ready to seek out and destroy them. Don't bury your head in the sand – ignoring errors won't make them disappear.

An important duty for developers is to test the newly created code, but you must not forget that testing isn't a way to prove that the code is error-free. Paradoxically, the only proof testing can provide is that your code contains errors. Don’t think you can relax after a successful test.

The second important aspect of software testing is strictly psychological. It's a truth known for years that authors – even those who are reliable and self-aware – **aren't able to objectively evaluate and verify their works**.

This is why each novelist needs an editor and each programmer needs a tester. Some say – a little spitefully but truthfully – that developers test the code to show their perfection, not to find problems that may frustrate them. Testers are free of such dilemmas, and this is why their work is more effective and profitable.

Of course, this doesn't absolve you from being attentive and careful. Test your code as best you can. Don't make the testers' work too easy.

Your primary duty is to **ensure that you’ve checked all execution paths** your code can go through. Does that sound mysterious? Nothing of the kind!

If you're going to test your code fairly and you want to sleep soundly and to dream without nightmares (nightmares about bugs can be devastating for a developer’s performance) you are obliged to prepare a test data set that will force your code to negotiate all possible paths.

In our example, the set should contain at least three float values: one positive, one negative, and zero.

# **When Python closes its eyes**

Such a test is crucial. We want to show you why you mustn't skip it. Look at the code in the editor.

We intentionally introduced an error into the code – we hope your watchful eyes noticed it immediately. Yes, we removed just one letter and in effect, the valid `print()` function invocation turns into the obviously invalid clause "`prin()`". There is no such function as "`prin()`" in our program's scope, but is it really obvious for Python?

Run the code and enter `0`.

As you can see, the code finishes its execution without any obstacles.

How is that possible? Why does Python **overlook** such an evident developer mistake?

Can you find the answers to these fundamental questions?

 You need to accept that, firstly, testers are the developer’s best friends – don't treat the bugs they discover as an offense or a malignancy; and, secondly, each bug the testers find is a bug that won't affect the users. Both factors are valuable and worth your attention.

## **Bug vs. debug**

The basic measure a developer can use against bugs is – unsurprisingly – a **debugger**, while the process during which bugs are removed from the code is called **debugging**. According to an old joke, debugging is a complicated mystery game in which you are simultaneously the murderer, the detective, and – the most painful part of the intrigue – the victim. Are you ready to play all these roles? Then you must arm yourself with a debugger.

A debugger is a specialized piece of software that can control how your program is executed. Using the debugger, you can execute your code line-by-line, inspect all the variables' states and change their values on demand without modifying the source code, stop program execution when certain conditions are or aren't met, and do lots of other useful tasks.

We can say that every IDE is equipped with a more or less advanced debugger. Even IDLE has one, although you may find its handling a bit complicated and troublesome. If you want to make use of IDLE's integrated debugger, you should activate it using the “Debug” entry in the main IDLE window menu bar. It's the start point for all debugger facilities.

debugger visualizes variables and parameter values, and note the call stack which shows the chain of invocations leading from the currently executed function to the interpreter level.

# ***print* debugging**

This form of debugging, which can be applied to your code using any kind of debugger, is sometimes called **interactive debugging**. The meaning of the term is self-explanatory – the process needs your (the developer's) interaction to be performed.

Some other debugging techniques can be used to hunt bugs. It's possible that you aren't able or don't want to use a debugger (the reasons may vary). Are you helpless then? Absolutely not!

You may use one of the simplest and the oldest (but still useful) debugging tactics known as **print debugging**. The name speaks for itself – you just insert several additional `print()` invocations inside your code to output data which illustrates the path your code is currently negotiating. You can output the values of the variables which may affect the execution.

These printouts may output meaningful text like *"I am here"*, *"I entered the `foo()` function"*, *"The result is `0`"*, or they may contain sequences of characters that are legible only to you. Please don't use obscene or indecent words for the purpose, even though you may feel a strong temptation – your reputation can be ruined in a moment if these antics leak to the public.

Here are some tips which may help you to find and eliminate the bugs. None of them is either ultimate or definitive. Use them flexibly and rely on your intuition. Don't believe yourself – check everything twice.
1. **Rubber duck debugging** (or **rubberducking**) is a [debugging](https://en.wikipedia.org/wiki/Debugging) technique in [software engineering](https://en.wikipedia.org/wiki/Software_engineering), wherein a [programmer](https://en.wikipedia.org/wiki/Programmer) explains their code, step by step, in [natural language](https://en.wikipedia.org/wiki/Natural_language)—either aloud or in writing—to reveal mistakes and misunderstandings.

Programmers often discover solutions while explaining a problem to someone else, even to people with no programming knowledge. Describing the code, and comparing to what it actually does, exposes inconsistencies.[[4]](https://en.wikipedia.org/wiki/Rubber_duck_debugging#cite_note-cardboarddog-4) Explaining a subject also forces the programmer to look at it from new perspectives and [can provide a deeper understanding](https://en.wikipedia.org/wiki/Learning_by_teaching).[[5]](https://en.wikipedia.org/wiki/Rubber_duck_debugging#cite_note-5)

1. **Try to isolate the problem**. You can extract the part of your code that is suspected of being responsible for your troubles and run it separately. You can comment out parts of the code that obscure the problem. Assign concrete values to variables instead of reading them from the input. Test your functions by applying predictable argument values. Analyze the code carefully. Read it aloud.

1. If the bug has appeared recently and didn't show up earlier, **analyze all the changes you've introduced into your code** – one of them may be the reason.

1. **Take a break**, drink a cup of coffee, take your dog and go for a walk, read a good book for a moment or two, make a phone call to your best friend – you'll be surprised how often it helps.

1. **Be optimistic** – you'll find the bug eventually; we promise you this.

# **Unit testing – a higher level of coding**

There is also one important and widely used programming technique that you will have to adopt sooner or later during your developer career – it's called unit testing. The name may a bit confusing, as it's not only about testing the software, but also (and most of all) about how the code is written.

To make a long story short – unit testing assumes that tests are inseparable parts of the code and preparing the test data is an inseparable part of coding. This means that when you write a function or a set of cooperating functions, you're also obliged to create a set of data for which your code's behavior is predictable and known.

Moreover, you should equip your code with an interface that can be used by an automated testing environment. In this approach, any amendment made to the code (even the least significant) should be followed by the execution of all the unit tests accompanied by your source.

To standardize this approach and make it easier to apply, Python provides a dedicated module named `unittest`. We're not going to discuss it here – it's a broad and complex topic.

Therefore, we’ve prepared a separate course and certification path for this subject. It is called **“Testing Essentials with Python”**, and we invite you to participate in it.

# **Key takeaways – Exceptions**

1. In Python, there is a distinction between two kinds of errors:

- **syntax errors** (parsing errors), which occur when the parser comes across a statement that is incorrect. For example:`print("Hello, World!) File "main.py", line 1 print("Hello, World!) ^
SyntaxError: EOL while scanning string literal`
    
    Trying to execute the following line:
    
    will cause a *SyntaxError*, and result in the following (or similar) message being displayed in the console:
    
    **output**
    
    Pay attention to the arrow – it indicates the place where the Python parser has run into trouble. In our case, it's the missing double quote. Did you notice it?
    
- **exceptions**, which occur even when a statement/expression is syntactically correct; these are the errors that are detected during execution when your code results in an error which is not *uncoditionally fatal*. For example:`print(1/0)Traceback (most recent call last): File "main.py", line 1, in print(1/0)
ZeroDivisionError: division by zero`
    
    Trying to execute the following line:
    
    will cause a *ZeroDivisionError* exception, and result in the following (or similar) message being displayed in the console:
    
    **output**
    
    Pay attention to the last line of the error message – it actually tells you what happened. There are many different types of exceptions, such as *ZeroDivisionError*, *NameError*, *TypeError*, and many more; and this part of the message informs you of what type of exception has been raised. The preceding lines show you the context in which the exception has occured.
    

2. You can "catch" and handle exceptions in Python by using the *try-except* block. So, if you have a suspicion that any particular snippet may raise an exception, you can write the code that will gracefully handle it, and will not interrupt the program. Look at the example:

`while True:`

`try:`

    `number = int(input("Enter an integer number: "))`

    `print(number/2)`

    `break`

`except:`

    `print("Warning: the value entered is not a valid number. Try again...")`

```

```

The code above asks the user for input until they enter a valid integer number. If the user enters a value that cannot be converted to an int, the program will print `Warning: the value entered is not a valid number. Try again...`, and ask the user to enter a number again. What happens in such a case?

1. The program enters the *while* loop.
2. The `try` block/clause is executed. The user enters a wrong value, for example: `hello!`.
3. An exception occurs, and the rest of the `try` clause is skipped. The program jumps to the `except` block, executes it, and then continues running after the *try-except* block.

If the user enters a correct value and no exception occurs, the subsequent instructions in the *try* block are executed.

3. You can handle multiple exceptions in your code block. Look at the following examples:

`while True:`

`try:`

    `number = int(input("Enter an int number: "))`

`print(5/number)`

    `break`

`except ValueError:`

    `print("Wrong value.")`

`except ZeroDivisionError:`

    `print("Sorry. I cannot divide by zero.")`

`except:`

    `print("I don't know what to do...")`

```

```

You can use multiple *except* blocks within one *try* statement, and specify particular exception names. If one of the `except` branches is executed, the other branches will be skipped. Remember: you can specify a particular built-in exception only once. Also, don't forget that the **default** (or generic) exception, that is the one with no name specified, should be placed **at the bottom of the branch** (use the more specific exceptions first, and the more general last).

You can also specify and handle multiple built-in exceptions within a single *except* clause:

`while True:`

`try:`

    `number = int(input("Enter an int number: "))`

`print(5/number)`

    `break`

`except (ValueError, ZeroDivisionError):`

    `print("Wrong value or No division by zero rule broken.")`

`except:`

    `print("Sorry, something went wrong...")`

```

```

4. Some of the most useful Python built-in exceptions are: *ZeroDivisionError*, *ValueError*, *TypeError*, *AttributeError*, and *SyntaxError*. One more exception that, in our opinion, deserves your attention is the *KeyboardInterrupt* exception, which is raised when the user hits the interrupt key (CTRL-C or Delete). Run the code above and hit the key combination to see what happens.

To learn more about the Python built-in exceptions, consult the official [Python documentation](https://docs.python.org/3/library/exceptions.html#bltin-exceptions).

5. Last but not least, you should remember about testing and debugging your code. Use such debugging techniques as *print* debugging; if possible – ask someone to read your code and help you to find bugs in it or to improve it; try to isolate the fragment of code that is problematic and susceptible to errors: **test your functions** by applying predictable argument values, and try to **handle** the situations when someone enters wrong values; **comment out** the parts of the code that obscure the issue. Finally, take breaks and come back to your code after some time with a fresh pair of eyes.

## TIC TAC TOE Game

```bash
from random import randrange

def display_board(board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.

    print("+-------+-------+-------+")
    for row in board:
        print("|       |       |       |")
        print("|", end="")
        for cell in row:
            print(f"    {cell}  |",end="")
        print("\n|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    # The function accepts the board's current status, asks the user about their move, 
    # checks the input, and updates the board according to the user's decision.
    while True:
        user_input = input("Enter a number between 1-9 :")

        if not user_input.isdigit():
            print("Invalid input. Enter a number.")
            continue

        user_input = int(user_input)

        if user_input < 1 or user_input > 9:
            print(" please Enter a number which is in range 1-9...")
            continue

        row = (user_input-1) //3 
        column = (user_input-1) % 3

        if board[row][column] in ["X","$"]:
            print("field already occupied")
            continue

        board[row][column] = "$"
        break

        
        

def make_list_of_free_fields(board):
    # The function browses the board and builds a list of all the free squares; 
    # the list consists of tuples, while each tuple is a pair of row and column numbers.4

    free = []
    for r in range(3):
        for c in range(3):
            if board[r][c] not in ["X","$"]:
                free.append((r,c))
    return free
    

def victory_for(board, sign):
    # The function analyzes the board's status in order to check if 
    # the player using 'O's or 'X's has won the game
    for row in board:
        if row.count(sign) == 3 :
            return True
        
    for column in range(3):
        if board[0][column] == board[1][column] == board[2][column] == sign:
            return True
        
    #Diagonals
    if board[0][0] == board[1][1] == board[2][2] == sign:
        return True
    if board[0][2] == board[1][1] == board[2][0] == sign:
        return True
    
    return False

def draw_move(board):
    # The function draws the computer's move and updates the board.
    free = make_list_of_free_fields(board)
    if free:
        r, c = free[randrange(len(free))]
        board[r][c] = "X"
    

board = [
        [1, 2, 3],
        [4, 'X', 6],
        [7, 8, 9]
    ]

display_board(board)

while True:

    enter_move(board)
    display_board(board)

    if victory_for(board,"$"):
        print("You won !")
        break

    if not make_list_of_free_fields(board):
        print("Its a tie")
        break

    
    draw_move(board)
    print("Computer move...")
    display_board(board)

    if victory_for(board,"X"):
        print("Computer won break")
        break

    if not make_list_of_free_fields(board):
        print("Its a tie")
        break

```

# **Congratulations! You have completed Module 4.**

Well done! You've reached the end of Module 4 and completed a major milestone in your Python programming education. Here's a short summary of the objectives you've covered and become familiar with in Module 4:

- the defining and using of functions − their rationale, purpose, conventions, and traps;
- the concept of passing arguments in different ways and setting their default values, along with the mechanisms of returning the function's results;
- name scope issues;
- new data aggregates: tuples and dictionaries, and their role in data processing;
- the concept of exceptions, and the importance of code testing and debugging.

You are now ready to take the module quiz and attempt the final challenge: Module 4 Test, which will help you gauge what you've learned so far.

```bash
bhanu@pradeep:~/projects/python$ python3 tic_tac_toe.py 
+-------+-------+-------+
|       |       |       |
|    1  |    2  |    3  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    4  |    X  |    6  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    7  |    8  |    9  |
|       |       |       |
+-------+-------+-------+
Enter a number between 1-9 :6
+-------+-------+-------+
|       |       |       |
|    1  |    2  |    3  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    4  |    X  |    $  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    7  |    8  |    9  |
|       |       |       |
+-------+-------+-------+
Computer move...
+-------+-------+-------+
|       |       |       |
|    X  |    2  |    3  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    4  |    X  |    $  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    7  |    8  |    9  |
|       |       |       |
+-------+-------+-------+
Enter a number between 1-9 :9
+-------+-------+-------+
|       |       |       |
|    X  |    2  |    3  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    4  |    X  |    $  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    7  |    8  |    $  |
|       |       |       |
+-------+-------+-------+
Computer move...
+-------+-------+-------+
|       |       |       |
|    X  |    2  |    3  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    4  |    X  |    $  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    X  |    8  |    $  |
|       |       |       |
+-------+-------+-------+
Enter a number between 1-9 :3
+-------+-------+-------+
|       |       |       |
|    X  |    2  |    $  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    4  |    X  |    $  |
|       |       |       |
+-------+-------+-------+
|       |       |       |
|    X  |    8  |    $  |
|       |       |       |
+-------+-------+-------+
You won !
```

```bash
# Good Example 
dictionary = {'one': 'two', 'three': 'one', 'two': 'three'}
v = dictionary['one']

print("start")
for k in range(len(dictionary)):
    v = dictionary [v]
    print(k)
    print(v)

print(v)

#Example 2 
my_list = ['Mary', 'had', 'a', 'little', 'lamb']
def my_list(my_list):
    del my_list[3] # overshadowing..
    my_list[3] = 'ram'  
    return my_list
print(my_list(my_list))

#Example 3
lst = [i for i in range(-1,-2)]

print(lst)

[]
```

      

*—Thank you—-*