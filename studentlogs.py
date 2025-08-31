from tkinter import*
from tkinter import messagebox
from tkinter.filedialog import*

root = Tk()
dic = {}


def clearall():
    clear()
    student_list.delete(0,END)

def clear():
    name_entry.delete(0,END)
    student_num_entry.delete(0,END)
    science_entry.delete(0,END)
    math_entry.delete(0,END)
    percentage_entry.delete(0,END)

def save():
    File = asksaveasfile(defaultextension=".txt")
    if File:
        print(dic,file = File)
        clearall()
    else:
        messagebox.showerror("Error","Provide file name")

def open():
    global dic

    file = askopenfile(title = "Open")
    if file:
        dic = eval(file.read())

        for i in dic:
            student_list.insert(END,i)
    else:
        messagebox.showerror("Error", "Please select a file")


def delete():
    index = student_list.curselection()
    if index:
        
        name = student_list.get(index)
        student_list.delete(index)
        del dic[name]
        clear()
    else:
        messagebox.showerror("Error", "Select student name")

def add():
    global dic
    name = name_entry.get()
    if name != "":
        if name not in dic.keys():
            student_list.insert(END, name)
            dic[name] = (student_num_entry.get(),science_entry.get(), math_entry.get(), percentage_entry.get())
        clear()
    else:
        messagebox.showerror("Error", "Please provide a name")

def showinfo(event):
    newwindow = Tk()
    index = student_list.curselection()
    if index:

        name = student_list.get(index)
        values = dic[name]
        studentnumval = values[0]
        scienceval = values[1]
        mathsval = values[2]
        percentageval = values[3]
        display = "Name: "+name+"\n"+"Student Numeber: "+studentnumval+"\n"+"Science grades: "+scienceval+"\n"+"Maths grades: "+mathsval+"\n"+"Percentage: "+ percentageval
        infolabel = Label(newwindow, text = display)
        infolabel.pack(side = "top")

def editinfo():
    clear()
    index = student_list.curselection()
    if index:
        name_entry.insert(0,student_list.get(index))
        values = dic[name]
        student_num_entry.insert(0,values[0])
        science_entry.insert(0,values[1])
        math_entry.insert(0,values[2])
        percentage_entry.insert(0,values[3])
    else:
        messagebox.showerror("Error", "Please select a student")
root.geometry("800x400")
root.config(bg = "light grey")

title = Label(root, text = "STUDENT REPORT LOG", bg = "light grey", fg = "black")
title.place(x = 15, y = 10)

name = Label(root, text = "Name: ", fg = "Black", bg = "light grey")
name.place(x = 25, y = 50)

student_num = Label(root, text = "Roll Number: ", bg = "light grey", fg = "black")
student_num.place(x = 15, y = 100)

name_entry = Entry(root, width = 20)
name_entry.place(y = 50, x = 115)

student_num_entry = Entry(root, width = 20)
student_num_entry.place(x = 115, y = 100)


science = Label(root, text = "Science Marks: ", bg = "light grey", fg = "black")
science.place(y = 50, x = 450)

math = Label(root, text = "Maths Marks: ", bg = "light grey", fg = "black")
math.place(x = 450, y = 100)

percentage = Label(root, text = "Percentage: ", bg = "light grey", fg = "black")
percentage.place(x = 450, y = 150)

science_entry = Entry(root, width = 20)
science_entry.place(x = 550, y = 50)

math_entry = Entry(root, width  = 20)
math_entry.place(x = 550, y = 100)

percentage_entry = Entry(root, width = 20)
percentage_entry.place(x = 550, y = 150)


student_list = Listbox(root, width = 115, bg = "light blue")
student_list.place(x = 50, y = 200)
student_list.bind("<<ListboxSelect>>",showinfo)


edit = Button(root, text = "Edit", bg = "light grey", fg = "black", width = 9, command = editinfo)
edit.place(x = 25, y = 370)


delete = Button(root, text = "Delete", bg = "light grey", fg = "black", width = 9, command = delete)
delete.place(x = 175, y = 370)

open = Button(root, text  = "Open", bg = "light grey", fg = "black", width = 9, command = open)
open.place(x = 325, y = 370)

add = Button(root, text = "Update/Add", bg = "light grey", fg = "black", width = 9, command = add)
add.place(x = 475, y = 370)

Save = Button(root, text = "Save", bg = "light grey", fg = "black", width = 20, command = save)
Save.place(x = 625, y = 370)


root.mainloop()