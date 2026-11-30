# run the following command from the Terminal: pip install pandas pillow
#import
from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

# --------------------
# Window setup
# --------------------
window = Tk()
window.title('CCSU Mobile App')
window.geometry("700x600")
window.resizable(0, 0)
window.configure(bg='light blue')
# --------------------
# Make white in logo transparent and show it
# --------------------
img = Image.open('logo1.png')
# Pillow>=10 changed ANTIALIAS; this keeps it compatible
try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

img = img.convert("RGBA")
data = img.getdata()

newData = []
for item in data:
    # if pixel is white, make it transparent; else keep it
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)
img.save("transparent.png")

logo = Image.open("transparent.png")
logo = ImageTk.PhotoImage(logo)
logoLabel = Label(window, image=logo, bg='light blue')
logoLabel.place(x=1, y=1)
# --------------------
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")
# Label used to display results
lb = Label(window, justify="left", bg="light blue", anchor="w")
lb.place(x=240, y=150)
# --------------------
# button 1: calendar
def calender():
    df = pd.DataFrame(data, columns=['CalendarDate'])
    selected_rows = df[~df['CalendarDate'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=130)
# button 2: buildings
def building():
    df = pd.DataFrame(data, columns=['Buildings'])
    selected_rows = df[~df['Buildings'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=300, y=130)
# button 3: faculty
def faculty():
    df = pd.DataFrame(data, columns=['FacultyName'])
    selected_rows = df[~df['FacultyName'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=300, y=130)

#button4 school of business

def school_of_business():
    departments = [
        "Accounting",
        "Finance",
        "Management & Organization",
        "Marketing",
        "Management Information Systems (MIS)",
        "Business Analytics"
    ]
    output = "School of Business:\n"
    for item in departments:
        output = output + "- " + item + "\n"
        lb.config(text=output)
        lb.place(x=300, y=130)

#button5 MIS department

def mis_department():
    courses = [
        "Intro to MIS",
        "Database Management",
        "Systems Analysis & Design",
        "Business Analytics / Data Visualization",
        "Networks & Information Security",
        "Project Management",
        "Python for Business Applications"
    ]
    output = "MIS Department Core Courses:\n"
    for course in courses:
        output = output + "- " + course + "\n"
        lb.config(text=output)
        lb.place(x=300, y=130)
# --------------------
button1 = Button(window, text='Calender', command=calender, bg="light green")
button1.place(x=120, y=70)

button2 = Button(window, text='Buildings', command=building, bg="light green")
button2.place(x=210, y=70)

button3 = Button(window, text='Faculty', command=faculty, bg="light green")
button3.place(x=300, y=70)

button4 = Button(window, text='School of Business', command=school_of_business, bg="light green")
button4.place(x=379, y=70)

button5 = Button(window, text='MIS Department', command=mis_department, bg="light green")
button5.place(x=530, y=70)

window.mainloop()
