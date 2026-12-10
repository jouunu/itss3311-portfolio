#grade_book_lookup.py
#===============================================
#ITSS 3311 - Assignment 4: Student Grade Book Lookup
#Student Name: Joana Johnson Henry
#Date: 9/21/2026
#File: grade_book_lookup.py
#
#Description:
#Looks up a student in a grade book dictionary. If found,
#reports stats. If not found, offers to add the student.
#Uses: dictionaries, lists, sum(), len(), max(), sorted()
#===============================================

#Start Code

class_grades = {
    "Zoe Maz": [98, 90, 91, 67, 85], 
    "Joana Julie": [43, 23, 99, 69, 72],
    "Krishna Pav": [62, 99, 70, 32, 57],
    "Aimee Asher": [99, 100, 92, 88, 81],
    "Fernanda Lopez": [72, 89, 41, 91, 55]}

user_lookup = input("Enter a student's name: ")

if user_lookup in class_grades:
    scores_list = class_grades[user_lookup]
    print(f"{user_lookup}'s scores:", scores_list)

#Find average
    average = sum(scores_list) / len(scores_list)
    print("Average score:", average)

#Find highest
    highest = max(scores_list)
    print("Highest score:", highest)

#Find how many are above average
    scores_above = sum(1 for s in scores_list if s > average)
    print("Scores above average:", scores_above)

#Sort the list
    sorted_scores = sorted(scores_list, reverse=True)
    print("Scores greatest to least:", sorted_scores)

#If student not in gradebook, offer to add them
else:
    print(user_lookup, "is not in the gradebook.")
    print("Would you like to add", user_lookup, "?")
    new_yes = input("Enter yes or no: ")

#Using split, divide scores and convert to int for calculations
    if new_yes == "yes":
        new_rawscores = input("Add 5 grades (separated with commas): ")
        new_scores = new_rawscores.split(",")

        newscores_list = [int(n.strip()) for n in new_scores]

        class_grades[user_lookup] = newscores_list
        print(user_lookup, "added!")
        print(f"{user_lookup}'s Scores:", newscores_list)

#Find average
        new_average = sum(newscores_list) / len(newscores_list)
        print("Average score:", new_average)

#Find highest
        new_highest = max(newscores_list)
        print("Highest score:", new_highest)

#Find how many are above average
        newscores_above = sum(1 for s in newscores_list if s > new_average)
        print("Scores above average:", newscores_above)

#Sort the list
        newsorted_scores = sorted(newscores_list, reverse=True)
        print("Scores greatest to least:", newsorted_scores)


    if new_yes == "no":
        print("Thank you for using gradebook!")

#End code
