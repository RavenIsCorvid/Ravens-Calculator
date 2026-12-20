**[📖 Read my Journal](./Journal.md)**

---

# To add/fix:
- Doesn't work with spaces✅
- Works only left to right✅
- Doesn't work with brackets
- Exponents
- Doesn't work with unary operators like -5
- No decimal numbers support
- No support for non-leading decimals e.g .5, .25
- Support for multi-digit number
- Single number input or equation with no usable content handling

---

### Functions of Format_equation
- Clean and format the input string to feed into Lexer (e.g., cleaning spaces and '\n', adding boundary operator)
- Handle empty equations, i.e., no usable characters left after cleaning
- Validate parentheses, i.e., checking if parentheses are complete
- Handle empty parentheses, i.e, '()'

### Functions of Lexer
- Process the formatted string into a token list to feed into Parser
- Handle incorrect format (e.g., two Atom object(number) right next to each other in the token list produced by Lexer)
- Handle unknown characters, i.e, characters that are not numbers or not in 'operator_table'

### Functions of Parser
- Process the tokens produced by Lexer into a tree data structure
- Calculate and return the value of the tree structure

---
# Milestone 1
### Day 4
### Commit: Revamped the entire system to fix...

Phew...😮‍💨. After an agonizing afternoon, another excruciating afternoon, and a surprisingly rewarding morning, I can confidently say I have finally implemented the basic features of *My Calculator*. Ba-dum Bum🥁!
But it wouldn't have been possible(I mean it's possible but it would have taken wayyy too long) without the help of my friend @Mhk-debug, which subsequently lead to me finding the video linked below⬇️


[<img src="https://img.youtube.com/vi/0c8b7YfsBKs/maxresdefault.jpg" width="600"/>](https://www.youtube.com/watch?v=0c8b7YfsBKs)


> [!NOTE]
> My version of the algorithm is quite different from the video's in terms of how it works
