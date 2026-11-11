# GUI_Addition:

# 1. Creating Library for GUI Development
from tkinter import *

# 9. Creating logic to make adding of two numbers
def displayEmployee():
    employee_name.set(textBox1.get())
    employee_phone.set(textBox2.get())
    employee_department.set(textBox3.get())
    employee_experience.set(textBox4.get())
    employee_id.set(textBox5.get())
    employee_email.set(textBox6.get())
    employee_address.set(textBox7.get())
    employee_education.set(textBox8.get())  

# 2. To Creating Window
root = Tk()

employee_name = StringVar()
employee_phone = StringVar()
employee_department = StringVar()
employee_experience = StringVar()
employee_id = StringVar()
employee_email = StringVar()
employee_address = StringVar()
employee_education = StringVar()

# 4. Creating window Title and window size
root.title("Employee Record Management")   # Window Title
root.geometry("1400x600") # Window Size H x W

# 5. Creating Label(Text/Font) in the window by using 3 postiions(Grid, Place, pack)
Label(root, text="Enter Your Employee Full Name:").grid(row=0, column=0)
Label(root, text="Enter Your Employee Phone Number:").grid(row=1, column=0)
Label(root, text="Enter Your Employee Department:").grid(row=2, column=0)
Label(root, text="Enter Your Employee Experience:").grid(row=3, column=0)

Label(root, text="Enter Your Employee Id:").grid(row=0, column=3)
Label(root, text="Enter Your Employee Email:").grid(row=1, column=3)
Label(root, text="Enter Your Employee Address:").grid(row=2, column=3)
Label(root, text="Enter Your Employee Education:").grid(row=3, column=3)

# 6. Creating Text Boxes, for entering values
textBox1 = Entry(root, fg ="red")
textBox1.grid(row=0, column=1)

textBox2 = Entry(root, fg ="red")
textBox2.grid(row=1, column=1)

textBox3 = Entry(root, fg ="red")
textBox3.grid(row=2, column=1)

textBox4 = Entry(root, fg ="red")
textBox4.grid(row=3, column=1)      

textBox5 = Entry(root, fg ="red")
textBox5.grid(row=0, column=4)

textBox6 = Entry(root, fg ="red")
textBox6.grid(row=1, column=4)

textBox7 = Entry(root, fg ="red")
textBox7.grid(row=2, column=4)

textBox8 = Entry(root, fg ="red")
textBox8.grid(row=3, column=4)

# 7. Displaying result from the addition of two number

Label(root, text="Employee Full Name :").grid(row=15, column=0)
Label(root, textvariable=employee_name, fg="red").grid(row=15, column=1)

Label(root, text="Employee Phone Number :").grid(row=15, column=2)
Label(root, textvariable=employee_phone, fg="red").grid(row=15, column=3)

Label(root, text="Employee Department :").grid(row=16, column=0)
Label(root, textvariable=employee_department, fg="red").grid(row=16, column=1)

Label(root, text="Employee Experience :").grid(row=16, column=2)
Label(root, textvariable=employee_experience, fg="red").grid(row=16, column=3)

Label(root, text="Employee Id :").grid(row=17, column=0)
Label(root, textvariable=employee_id, fg="red").grid(row=17, column=1)

Label(root, text="Employee Email :").grid(row=17, column=2)
Label(root, textvariable=employee_email, fg="red").grid(row=17, column=3)

Label(root, text="Employee Address :").grid(row=18, column=0)
Label(root, textvariable=employee_address, fg="red").grid(row=18, column=1)

Label(root, text="Employee Education :").grid(row=18, column=2)
Label(root, textvariable=employee_education, fg="red").grid(row=18, column=3)

Label(root, text="").grid(row=29, column=0)

Jan_salary = Entry(root, fg ="red")
Jan_salary.grid(row=30, column=1)

Feb_salary = Entry(root,fg ="red")
Feb_salary.grid(row=31, column=1)

mar_salary = Entry(root, fg ="red")
mar_salary.grid(row=32, column=1)

Apr_salary = Entry(root, fg ="red")
Apr_salary.grid(row=33, column=1)       

May_salary = Entry(root, fg ="red")
May_salary.grid(row=34, column=1)

Jun_salary = Entry(root, fg ="red")
Jun_salary.grid(row=35, column=1)

Jul_salary = Entry(root, fg ="red")
Jul_salary.grid(row=36, column=1)

Aug_salary = Entry(root, fg ="red")
Aug_salary.grid(row=37, column=1)   

Sep_salary = Entry(root, fg ="red")
Sep_salary.grid(row=38, column=1)

Oct_salary = Entry(root, fg ="red")
Oct_salary.grid(row=39, column=1)   

Nov_salary = Entry(root, fg ="red")
Nov_salary.grid(row=40, column=1)

Dec_salary = Entry(root, fg ="red")
Dec_salary.grid(row=41, column=1)

# Salary of every month of employee

total_salary = StringVar()

def calculateSalary():

    total = (
        float(Jan_salary.get()) +
        float(Feb_salary.get()) +
        float(mar_salary.get()) +
        float(Apr_salary.get()) +
        float(May_salary.get()) +
        float(Jun_salary.get()) +
        float(Jul_salary.get()) +
        float(Aug_salary.get()) +
        float(Sep_salary.get()) +
        float(Oct_salary.get()) +
        float(Nov_salary.get()) +
        float(Dec_salary.get())
    )

    total_salary.set(total)

 
Label(root, text="Enter Jan Salary Amount :").grid(row=30, column=0)
Label(root, text="Enter Feb Salary Amount :").grid(row=31, column=0)
Label(root, text="Enter Mar Salary Amount :").grid(row=32, column=0)
Label(root, text="Enter Apr Salary Amount :").grid(row=33, column=0)
Label(root, text="Enter May Salary Amount :").grid(row=34, column=0)
Label(root, text="Enter Jun Salary Amount :").grid(row=35, column=0)
Label(root, text="Enter Jul Salary Amount :").grid(row=36, column=0)
Label(root, text="Enter Aug Salary Amount :").grid(row=37, column=0)
Label(root, text="Enter Sep Salary Amount :").grid(row=38, column=0)
Label(root, text="Enter Oct Salary Amount :").grid(row=39, column=0)
Label(root, text="Enter Nov Salary Amount :").grid(row=40, column=0)
Label(root, text="Enter Dec Salary Amount :").grid(row=41, column=0)

Label(root, textvariable= Jan_salary, fg="red").grid(row=30,column=1)

Label(root, text="").grid(row=43, column=0)

Label(root, text="Total Financial Year Amount:").grid(row=44, column=0, columnspan=1)
Label(root, textvariable=total_salary,fg="red").grid(row=44, column=1)

# Enter Leaves ammount of employee

total_leaves = StringVar()

def calculateLeaves():

    total = (
        int(Jan_Leaves.get()) +
        int(Feb_Leaves.get()) +
        int(Mar_Leaves.get()) +
        int(Apr_Leaves.get()) +
        int(May_Leaves.get()) +
        int(Jun_Leaves.get()) +
        int(Jul_Leaves.get()) +
        int(Aug_Leaves.get()) +
        int(Sep_Leaves.get()) +
        int(Oct_Leaves.get()) +
        int(Nov_Leaves.get()) +
        int(Dec_Leaves.get())
    )

    total_leaves.set(total)

Label(root, text="Enter Jan Leaves Amount :").grid(row=30, column=2)
Label(root, text="Enter Feb Leaves Amount :").grid(row=31, column=2)
Label(root, text="Enter Mar Leaves Amount :").grid(row=32, column=2)
Label(root, text="Enter Apr Leaves Amount :").grid(row=33, column=2)
Label(root, text="Enter May Leaves Amount :").grid(row=34, column=2)
Label(root, text="Enter Jun Leaves Amount :").grid(row=35, column=2)
Label(root, text="Enter Jul Leaves Amount :").grid(row=36, column=2)
Label(root, text="Enter Aug Leaves Amount :").grid(row=37, column=2)
Label(root, text="Enter Sep Leaves Amount :").grid(row=38, column=2)
Label(root, text="Enter Oct Leaves Amount :").grid(row=39, column=2)
Label(root, text="Enter Nov Leaves Amount :").grid(row=40, column=2)
Label(root, text="Enter Dec Leaves Amount :").grid(row=41, column=2)

Label(root, text="Total Number of Leaves:").grid(row=44, column=2, columnspan=1)
Label(root,textvariable=total_leaves,fg="red").grid(row=44, column=3)

Jan_Leaves = Entry(root, fg ="red")
Jan_Leaves.grid(row=30, column=3)

Feb_Leaves = Entry(root, fg ="red")
Feb_Leaves.grid(row=31, column=3)

Mar_Leaves = Entry(root, fg ="red")
Mar_Leaves.grid(row=32, column=3)

Apr_Leaves = Entry(root, fg ="red")
Apr_Leaves.grid(row=33, column=3)

May_Leaves = Entry(root, fg ="red"  )
May_Leaves.grid(row=34, column=3)

Jun_Leaves = Entry(root, fg ="red")
Jun_Leaves.grid(row=35, column=3)

Jul_Leaves = Entry(root, fg ="red")
Jul_Leaves.grid(row=36, column=3)

Aug_Leaves = Entry(root, fg ="red")
Aug_Leaves.grid(row=37, column=3)

Sep_Leaves = Entry(root, fg ="red")
Sep_Leaves.grid(row=38, column=3)

Oct_Leaves = Entry(root, fg ="red")
Oct_Leaves.grid(row=39, column=3)

Nov_Leaves = Entry(root, fg ="red")
Nov_Leaves.grid(row=40, column=3)

Dec_Leaves = Entry(root, fg ="red")
Dec_Leaves.grid(row=41, column=3)

# Enter Jan Pt Amount of employee

total_pt = StringVar()

def calculatePT():

    total = (
        float(Jan_Pt_Leaves.get()) +
        float(Feb_Pt_Leaves.get()) +
        float(Mar_Pt_Leaves.get()) +
        float(Apr_Pt_Leaves.get()) +
        float(May_Pt_Leaves.get()) +
        float(Jun_Pt_Leaves.get()) +
        float(Jul_Pt_Leaves.get()) +
        float(Aug_Pt_Leaves.get()) +
        float(Sep_Pt_Leaves.get()) +
        float(Oct_Pt_Leaves.get()) +
        float(Nov_Pt_Leaves.get()) +
        float(Dec_Pt_Leaves.get())
    )

    total_pt.set(total)

Label(root, text="Enter Jan Pt Amount :").grid(row=30, column=4)
Label(root, text="Enter Feb Pt Amount :").grid(row=31, column=4)
Label(root, text="Enter Mar Pt Amount :").grid(row=32, column=4)
Label(root, text="Enter Apr Pt Amount :").grid(row=33, column=4)
Label(root, text="Enter May Pt Amount :").grid(row=34, column=4)
Label(root, text="Enter Jun Pt Amount :").grid(row=35, column=4)
Label(root, text="Enter Jul Pt Amount :").grid(row=36, column=4)
Label(root, text="Enter Aug Pt Amount :").grid(row=37, column=4)
Label(root, text="Enter Sep Pt Amount :").grid(row=38, column=4)
Label(root, text="Enter Oct Pt Amount :").grid(row=39, column=4)
Label(root, text="Enter Nov Pt Amount :").grid(row=40, column=4)
Label(root, text="Enter Dec Pt Amount :").grid(row=41, column=4)

Label(root, text="Total Pt Amount Debited :").grid(row=44, column=4, columnspan=1)
Label(root,textvariable=total_pt,fg="red").grid(row=44, column=5)

Jan_Pt_Leaves = Entry(root, fg ="red")
Jan_Pt_Leaves.grid(row=30, column=5)

Feb_Pt_Leaves = Entry(root, fg ="red")
Feb_Pt_Leaves.grid(row=31, column=5)

Mar_Pt_Leaves = Entry(root, fg ="red")
Mar_Pt_Leaves.grid(row=32, column=5)

Apr_Pt_Leaves = Entry(root, fg ="red")
Apr_Pt_Leaves.grid(row=33, column=5)

May_Pt_Leaves = Entry(root, fg ="red")
May_Pt_Leaves.grid(row=34, column=5)

Jun_Pt_Leaves = Entry(root, fg ="red")
Jun_Pt_Leaves.grid(row=35, column=5)

Jul_Pt_Leaves = Entry(root, fg ="red")
Jul_Pt_Leaves.grid(row=36, column=5)

Aug_Pt_Leaves = Entry(root, fg ="red")
Aug_Pt_Leaves.grid(row=37, column=5)

Sep_Pt_Leaves = Entry(root, fg ="red")
Sep_Pt_Leaves.grid(row=38, column=5)

Oct_Pt_Leaves = Entry(root, fg ="red")
Oct_Pt_Leaves.grid(row=39, column=5)

Nov_Pt_Leaves = Entry(root, fg ="red")
Nov_Pt_Leaves.grid(row=40, column=5)

Dec_Pt_Leaves = Entry(root, fg ="red")
Dec_Pt_Leaves.grid(row=41, column=5)

# label jan paid salary of employee

total_paid_salary = StringVar()

def calculatePaidSalary():

    total = (
        float(Jan_Paid_Salary.get()) +
        float(Feb_Paid_Salary.get()) +
        float(Mar_Paid_Salary.get()) +
        float(Apr_Paid_Salary.get()) +
        float(May_Paid_Salary.get()) +
        float(Jun_Paid_Salary.get()) +
        float(Jul_Paid_Salary.get()) +
        float(Aug_Paid_Salary.get()) +
        float(Sep_Paid_Salary.get()) +
        float(Oct_Paid_Salary.get()) +
        float(Nov_Paid_Salary.get()) +
        float(Dec_Paid_Salary.get())
    )

    total_paid_salary.set(total)

Label(root, text="Jan Paid Salary Amount :").grid(row=30, column=6)
Label(root, text="Feb Paid Salary Amount :").grid(row=31, column=6)
Label(root, text="Mar Paid Salary Amount :").grid(row=32, column=6)
Label(root, text="Apr Paid Salary Amount :").grid(row=33, column=6)
Label(root, text="May Paid Salary Amount :").grid(row=34, column=6)
Label(root, text="Jun Paid Salary Amount :").grid(row=35, column=6)
Label(root, text="Jul Paid Salary Amount :").grid(row=36, column=6)
Label(root, text="Aug Paid Salary Amount :").grid(row=37, column=6)
Label(root, text="Sep Paid Salary Amount :").grid(row=38, column=6)
Label(root, text="Oct Paid Salary Amount :").grid(row=39, column=6)
Label(root, text="Nov Paid Salary Amount :").grid(row=40, column=6)
Label(root, text="Dec Paid Salary Amount :").grid(row=41, column=6)

Label(root, text="Total Paid Salary Amount:").grid(row=44, column=6, columnspan=1)
Label(root,textvariable=total_paid_salary,fg="red").grid(row=44, column=7)

Jan_Paid_Salary = Entry(root, fg ="red")
Jan_Paid_Salary.grid(row=30, column=7)

Feb_Paid_Salary = Entry(root, fg ="red")
Feb_Paid_Salary.grid(row=31, column=7)

Mar_Paid_Salary = Entry(root, fg ="red")
Mar_Paid_Salary.grid(row=32, column=7)

Apr_Paid_Salary = Entry(root, fg ="red")
Apr_Paid_Salary.grid(row=33, column=7)

May_Paid_Salary = Entry(root, fg ="red")
May_Paid_Salary.grid(row=34, column=7)

Jun_Paid_Salary = Entry(root, fg ="red")
Jun_Paid_Salary.grid(row=35, column=7)

Jul_Paid_Salary = Entry(root, fg ="red")
Jul_Paid_Salary.grid(row=36, column=7)

Aug_Paid_Salary = Entry(root, fg ="red")
Aug_Paid_Salary.grid(row=37, column=7)

Sep_Paid_Salary = Entry(root, fg ="red")
Sep_Paid_Salary.grid(row=38, column=7)

Oct_Paid_Salary = Entry(root, fg ="red")
Oct_Paid_Salary.grid(row=39, column=7)

Nov_Paid_Salary = Entry(root, fg ="red")
Nov_Paid_Salary.grid(row=40, column=7)

Dec_Paid_Salary = Entry(root, fg ="red")
Dec_Paid_Salary.grid(row=41, column=7)

# 8. Creating a Button to generate the values
Button(root, text="Submit", command=displayEmployee).grid(row=10, column=3,)

Button(root, text="Calculate Salary", command=calculateSalary).grid(row=42, column=1)

Button(root, text="Calculate Leaves", command=calculateLeaves).grid(row=42, column=3)

Button(root, text="Calculate PT Amount", command=calculatePT).grid(row=42, column=5)

Button(root, text="Calculate Paid Salary", command=calculatePaidSalary).grid(row=42, column=7)
#3. To Stop the window, and need to view the window
mainloop()