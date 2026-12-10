# Student Grade Book Lookup

## What it does
This Python program looks up a student in a grade book. If the student is found, it shows their scores, average, highest score, how many scores are above average, and their scores sorted from greatest to least. 
If the student isn't found, it offers a question to add them by entering 5 grades, also revealing the same stats for them.

## How to run it
1. Make sure Python 3 is installed.
2. Download the `grade_book_lookup.py`file.
3. In a terminal, run: `python grade_book_lookup.py`
4. Enter a student's name. Try "Zoe Maz" to see a lookup, or a new name to add a student.

## Screenshot
![Grade Book Lookup running](screenshot_gradebook.png)

## AI and outside help
I wrote the code by myself.

## Discussion
It matters because changing the original data affects everything else that uses it (information silos), while working on a copy leaves the original safe.
In my grade book, I used sorted() to show scores from greatest to least, which makes a new sorted list and keeps the student's original scores in their original order.
If I used .sort() instead, it would have rearranged the stored data permanently.
This is important in real tools like CRMs and patient databases; when nurse searches a record and runs a report on it, the report should never accidentally change the actual record. 
Only adding a new student, like my program does when someone is missing, should change the stored data, and that should be a deliberate step.
