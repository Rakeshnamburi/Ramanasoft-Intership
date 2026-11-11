
from tkinter import *

# Function
def displayData():

    # Student Information
    student_name.set(textBox1.get())
    roll_number.set(textBox2.get())
    phone_number.set(textBox3.get())
    email_id.set(textBox4.get())
    branch.set(textBox5.get())
    section.set(textBox6.get())
    address.set(textBox7.get())

    # Student Marks
    java_marks.set(textBox8.get())
    dotnet_marks.set(textBox9.get())
    web_marks.set(textBox10.get())
    database_marks.set(textBox11.get())
    python_marks.set(textBox12.get())

    # Total & Average
    total = (float(textBox8.get()) +
             float(textBox9.get()) +
             float(textBox10.get()) +
             float(textBox11.get()) +
             float(textBox12.get()))

    average = total / 5

    total_marks.set(total)
    average_marks.set(str(round(average, 2)) + "%")


# Window
root = Tk()

root.title("Student Records")
root.geometry("1000x700")

# Student Information Variables
student_name = StringVar()
roll_number = StringVar()
phone_number = StringVar()
email_id = StringVar()
branch = StringVar()
section = StringVar()
address = StringVar()

# Student Marks Variables
java_marks = StringVar()
dotnet_marks = StringVar()
web_marks = StringVar()
database_marks = StringVar()
python_marks = StringVar()

# Result Variables
total_marks = StringVar()
average_marks = StringVar()

# Heading
Label(root, text="Creating Student Information",
      fg="blue").grid(row=0, column=0, columnspan=2)

# Labels
Label(root, text="Enter Student Name:").grid(row=1, column=0, sticky="w")
Label(root, text="Enter Student Roll Number:").grid(row=2, column=0, sticky="w")
Label(root, text="Enter Student Phone Number:").grid(row=3, column=0, sticky="w")
Label(root, text="Enter Student Email ID:").grid(row=4, column=0, sticky="w")
Label(root, text="Enter Student Branch:").grid(row=5, column=0, sticky="w")
Label(root, text="Enter Student Section:").grid(row=6, column=0, sticky="w")
Label(root, text="Enter Student Address:").grid(row=7, column=0, sticky="w")

Label(root, text="Enter Student Java Marks:").grid(row=8, column=0, sticky="w")
Label(root, text="Enter Student Dot Net Marks:").grid(row=9, column=0, sticky="w")
Label(root, text="Enter Student Web Development Marks:").grid(row=10, column=0, sticky="w")
Label(root, text="Enter Student Database Marks:").grid(row=11, column=0, sticky="w")
Label(root, text="Enter Student Python Marks:").grid(row=12, column=0, sticky="w")

# Entry Boxes
textBox1 = Entry(root)
textBox1.grid(row=1, column=1)

textBox2 = Entry(root)
textBox2.grid(row=2, column=1)

textBox3 = Entry(root)
textBox3.grid(row=3, column=1)

textBox4 = Entry(root)
textBox4.grid(row=4, column=1)

textBox5 = Entry(root)
textBox5.grid(row=5, column=1)

textBox6 = Entry(root)
textBox6.grid(row=6, column=1)

textBox7 = Entry(root)
textBox7.grid(row=7, column=1)

textBox8 = Entry(root)
textBox8.grid(row=8, column=1)

textBox9 = Entry(root)
textBox9.grid(row=9, column=1)

textBox10 = Entry(root)
textBox10.grid(row=10, column=1)

textBox11 = Entry(root)
textBox11.grid(row=11, column=1)

textBox12 = Entry(root)
textBox12.grid(row=12, column=1)

# Button
Button(root, text="Submit",
       command=displayData).grid(row=13, column=1)

# Student Information Display
Label(root, text="Student Marks Details",
      fg="blue").grid(row=15, column=0)

Label(root, text="Student Name :").grid(row=16, column=0)
Label(root, textvariable=student_name, fg="red").grid(row=16, column=1)

Label(root, text="Student Roll Number :").grid(row=16, column=2)
Label(root, textvariable=roll_number, fg="red").grid(row=16, column=3)

Label(root, text="Student Phone Number :").grid(row=16, column=4)
Label(root, textvariable=phone_number, fg="red").grid(row=16, column=5)

Label(root, text="Student Email :").grid(row=17, column=0)
Label(root, textvariable=email_id, fg="red").grid(row=17, column=1)

Label(root, text="Student Branch :").grid(row=17, column=2)
Label(root, textvariable=branch, fg="red").grid(row=17, column=3)

Label(root, text="Student Section :").grid(row=17, column=4)
Label(root, textvariable=section, fg="red").grid(row=17, column=5)

Label(root, text="Student Address :").grid(row=18, column=0)
Label(root, textvariable=address, fg="red").grid(row=18, column=1)

# Marks Display
Label(root, text="Student Subject Marks",
      fg="blue").grid(row=20, column=0)

Label(root, text="Java Marks :").grid(row=21, column=0)
Label(root, textvariable=java_marks, fg="red").grid(row=21, column=1)

Label(root, text="Dot Net Marks :").grid(row=21, column=2)
Label(root, textvariable=dotnet_marks, fg="red").grid(row=21, column=3)

Label(root, text="Web Development Marks :").grid(row=21, column=4)
Label(root, textvariable=web_marks, fg="red").grid(row=21, column=5)

Label(root, text="Database Marks :").grid(row=22, column=0)
Label(root, textvariable=database_marks, fg="red").grid(row=22, column=1)

Label(root, text="Python Marks :").grid(row=22, column=2)
Label(root, textvariable=python_marks, fg="red").grid(row=22, column=3)

# Total & Average
Label(root, text="Student Total & Average",
      fg="blue").grid(row=24, column=0)

Label(root, text="Student Total Marks :").grid(row=25, column=0)
Label(root, textvariable=total_marks, fg="red").grid(row=25, column=1)

Label(root, text="Student Average :").grid(row=25, column=2)
Label(root, textvariable=average_marks, fg="red").grid(row=25, column=3)

mainloop()