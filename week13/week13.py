# #Exercise1
# sentence = input("Please enter a sentence: ")
# sentence = sentence.lower()
# 
# counts = {}
# for ch in sentence:
#     if ch.isalpha():
#         counts[ch] = counts.get(ch, 0) + 1
# 
# for letter in sorted(counts):
#     print(letter, counts[letter])

# #Exercise2
# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] = inventory[fruit] + quantity
#     else:
#         inventory[fruit] = quantity
# 
# 
# new_inventory = {}
# add_fruit(new_inventory, 'strawberries', 10)
# print('strawberries' in new_inventory)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'strawberries', 25)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'bananas')
# print(new_inventory['bananas'])


# #Exercise3
# def translator(sentence):
#     pirate = {
#         "sir": "matey",
#         "hotel": "fleabag inn",
#         "student": "swabbie",
#         "boy": "matey",
#         "madam": "proud beauty",
#         "professor": "foul blaggart",
#         "hello": "avast",
#         "students": "swabbies",
#     }
#     words = sentence.split()
#     result = []
#     for word in words:
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# 
# print(translator("hello there students"))


# #Exercise4
# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#           "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
# 
# 
# def average(scores):
#     total = 0
#     for score in scores:
#         total = total + score
#     return total / len(scores)
# 
# 
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
# 
# 
# def reportCard(grades):
#     for name in grades:
#         avg = average(grades[name])
#         print(name, round(avg, 1), getGrade(avg))
# 
# 
# def topStudent(grades):
#     bestName = ""
#     bestAverage = -1
#     for name in grades:
#         avg = average(grades[name])
#         if avg > bestAverage:
#             bestAverage = avg
#             bestName = name
#     return bestName
# 
# 
# reportCard(grades)
# print(topStudent(grades))
# 
# 
# def addScore(grades, name, score):
#     grades[name].append(score)
# 
# 
# ayse = grades["Ayşe"]
# addScore(grades, "Ayşe", 100)
# print(ayse)


#Exercise5
def wordCount(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def mostCommon(counts):
    bestWord = ""
    bestCount = 0
    for word in counts:
        if counts[word] > bestCount:
            bestCount = counts[word]
            bestWord = word
    return bestWord


def palindromeWords(counts):
    result = []
    for word in counts:
        if len(word) >= 2 and word == word[::-1]:
            result.append(word)
    return result


text = "Anna ve Ali kayak yaptı ve Anna çok güldü ve kayak bitti"
counts = wordCount(text)
print(counts)
print("Most common:", mostCommon(counts))
print("Palindromes:", palindromeWords(counts))
