# Write your code here.


# Task 1
def hello():
    return "Hello!"


hello()


# Task 2
def greet(name):
    return f"Hello, {name}!"


greet("John")


# Task 3
def calc(a, b, operation="multiply"):
    try:
        match operation:

            case "add":
                return a + b
            case "subtract":
                return a - b
            case "multiply":
                return a * b
            case "divide":
                return a / b
            case "modulo":
                return a % b
            case "int_divide":
                return a // b
            case "power":
                return a**b
            case _:
                return "Invalid operation"
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"


calc(6, 3, "subtract")


# Task 4
def data_type_conversion(value, target_type):
    try:
        if target_type == "int":
            return int(value)
        elif target_type == "str":
            return str(value)
        elif target_type == "float":
            return float(value)
        elif target_type == "bool":
            return bool(value)
    except ValueError as e:
        return f"You can't convert {value} into a {target_type}."


data_type_conversion("123", int)


# Task 5
def grade(*scores):

    if not scores:
        return "No scores provided!"

    valid_scores = []

    for score in scores:
        try:
            numeric_score = float(score)
            if 0 < numeric_score <= 100:
                valid_scores.append(numeric_score)
        except (TypeError, ValueError):
            continue

    if not valid_scores:
        return "Invalid data was provided."

    average = sum(scores) / len(scores)

    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


grade(
    10,
    40,
    30,
)


# Task 6
def repeat(text, count):
    result = ""
    for i in range(count):
        result += text

    return result


print(repeat("Sam ", 5))


# Task
def student_scores(operation, **scores):

    if not scores:
        return "No score provided"

    if operation == "best":
        return max(scores, key=scores.get)

    elif operation == "mean":
        return sum(scores.values()) / len(scores)

    else:
        return "Invalid operation!!!"


student_scores("best", Sarah=70, John=80, Mary=90)


# Task 8
def titleize(text):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]

    words = text.split()
    result = []

    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1 or word.lower() not in little_words:
            result.append(word.capitalize())
        else:
            result.append(word.lower())
    return " ".join(result)


print(titleize("see me"))


# Task 9
def hangman(secret, guess):
    result = []

    for letter in secret:
        if letter in guess:
            result.append(letter)
        else:
            result.append("_")
    return "".join(result)


print(hangman("computer", "ter"))


# Task 10
def pig_latin(text):
    vowels = ["a", "e", "i", "o", "u"]
    result = []

    for word in text.split():
        print(word[:2])
        if word[0] in vowels:
            result.append(word + "ay")
        else:
            i = 0
            while i < len(word):
                if word[i] in vowels:
                    if i > 0 and word[i - 1] == "q":
                        result.append(word[i + 1 :] + word[: i + 1] + "ay")
                    else:
                        result.append(word[i:] + word[:i] + "ay")
                    break
                i += 1
    return " ".join(result)


print(pig_latin("aplphabet"))
print(pig_latin("book"))
print(pig_latin("quite"))
