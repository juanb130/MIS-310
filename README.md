MIS-310 Python & Data Analytics Portfolio

Overview

Welcome to my MIS-310 course portfolio! This repository brings together my favorite Python programming, GUI development, data preparation, and data visualization projects completed throughout the semester—including my Midterm Projects and Final Group Project.

Projects Included

1. Lecture-to-Notes Summarizer (Final Group Project)

File: Lecture Summarizer Notes GUI Dec 3.py

Summary: A desktop GUI application built with Tkinter and powered by Google's Gemini AI (gemini-3.5-flash-lite). Users can paste lecture transcripts, upload text-based or image-based PDFs, or attach infographic images to generate structured Markdown study notes with customizable length (Short, Standard, Detailed), optional key terms, and one-click .md/.txt export.

Tools Used: Python, Tkinter, PyMuPDF (pymupdf), Google GenAI SDK (google-genai)

2. Employee Record System (Midterm Project 1)

File: Midterm_Project 1.py

Summary: A desktop Employee Record System GUI that allows users to add, view, select, and edit employee records (name, department dropdown, and full-time/part-time checkbox) with input validation and a scrollable listbox.

Tools Used: Python, Tkinter (messagebox, Listbox, OptionMenu, Checkbutton)

3. CCSU Mobile App (Midterm Project 2 — Parts 1 & 2)

Files: Midterm_Project2Part1.py, Midterm_Project2Part2.py

Summary: A Tkinter desktop prototype of a CCSU campus information app featuring a custom transparent university logo and interactive buttons to view the Fall 2026 Academic Calendar, Campus Buildings, and Faculty from a CSV file. Part 2 expands the app with additional views for School of Business departments and MIS Department core courses.

Tools Used: Python, Tkinter, Pillow (PIL), Pandas

4. Member Data Diagnosis, Extraction & Visualization (Week 14 Assignment 7)

File: Week 14 Individual Assigment final draft.ipynb

Summary: A Jupyter Notebook analyzing members.csv (871 member records). Covers non-destructive dataset diagnosis (shape, info, describe, head, tail, sample), positional data extraction using .iloc, and three Matplotlib visualizations: a bar chart of average age by gym membership, a pie chart of membership status, and a histogram of member age distribution.

Tools Used: Python, Pandas, Matplotlib, Jupyter Notebook

5. Contacts Data Management & Joins (Week 12 Assignment)

File: JuanBrito_Individual_Assigment_Week12final.ipynb

Summary: A Pandas notebook working with contacts.csv and contact-states.csv. Demonstrates loading data with custom row indexes, sorting, filtering, detecting missing phone numbers, updating/deleting/appending records, and comparing Left vs. Inner joins.

Tools Used: Python, Pandas, Jupyter Notebook

6. GUI Calculator (Assignment 6)

File: Juan_BritoA6_GUI2.py

Summary: A functional desktop calculator with a grid layout supporting addition, subtraction, multiplication, division, decimal input, clearing, and error handling for invalid expressions.

Tools Used: Python, Tkinter

7. Regional Sales Dictionary Analysis (Week 7 Practice)

File: Week7 practice file.py

Summary: A foundational Python script using a dictionary and a for loop to iterate through regional sales figures (North, South, West), calculate totals, and check threshold conditions.

Tools Used: Python

8. Trip Forecast Calculator (Homework Assignment 1)

File: Juan_Brito_HA_1.py

Summary: A command-line calculator that collects a route name, travel time in minutes, and average speed (mph), converts minutes to hours, and outputs the estimated total distance and distance covered per 15 minutes.

Tools Used: Python

How to Run the Projects

Python Scripts (.py): Run any script from your terminal or PyCharm using:

python "filename.py"


(Note: Install pandas, matplotlib, pillow, pymupdf, and google-genai via pip for the GUI and data projects. For the Lecture-to-Notes Summarizer, replace the placeholder API key with your own Gemini API key.)

Jupyter Notebooks (.ipynb): Open in Jupyter Notebook or PyCharm with the corresponding .csv dataset in the same folder.

Skills Demonstrated

Python Fundamentals: Variables, user input, dictionaries, loops, functions, and error handling

GUI Development: Building interactive desktop applications with Tkinter and Pillow

Data Analysis & Preparation: Inspecting, filtering, cleaning, and joining datasets with Pandas

Data Visualization: Creating and interpreting bar charts, pie charts, and histograms with Matplotlib

AI Integration: Connecting Python applications to the Google Gemini API
