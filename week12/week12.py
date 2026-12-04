# #Exercise1
# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# list1 = [1, 2, 3, 4]
# list2 = ["Red", "Green", "Black"]
# combine_lists(list1, list2)


# #Exercise2
# def common_elements(list_a, list_b):
#     for item in list_a:
#         if item in list_b:
#             print(item)
#
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
# common_elements(list_a, list_b)


# #Exercise3
# def check_palindrome(lst):
#     if lst == lst[::-1]:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# check_palindrome([1, 2, 3, 2, 1])
# check_palindrome([1, 2, 3, 4])


# #Exercise4
# def second_largest(lst):
#     largest = max(lst)
#     second = None
#     for num in lst:
#         if num != largest:
#             if second is None or num > second:
#                 second = num
#     return second
# print(second_largest([10, 3, 8, 10, 2]))


# #Exercise5
# def filter_range(lst):
#     result = []
#     for num in lst:
#         if 10 <= num <= 50:
#             result.append(num)
#     return result
#
# print(filter_range([5, 10, 25, 50, 51, 3, 42]))


# def interleaveStrings(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleaveStrings("ABC", "123"))
# print(interleaveStrings("CAT", "DOG"))


# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result


# def isStrong(n):
#     total = 0
#     temp = n
#     while temp > 0:
#         digit = temp % 10
#         total += factorial(int(digit))
#         temp //= 10
#     return total == n
#
# print(isStrong(145))
# print(isStrong(123))


passed = 0
failed = 0
total = 0
count = 0

score = int(input("Enter Score:"))
while score != -1:
    if score >= 60:
        passed = passed + 1
    else:
        failed = failed + 1
    total = total + score
    count = count + 1
    score = int(input("Enter Score:"))

print("Passed: " + str(passed))
print("Failed: " + str(failed))
if count == 0:
    print("No scores entered")
    print("Average: " + str(total/count))














