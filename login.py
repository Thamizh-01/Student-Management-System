from cProfile import label
from tkinter import *
from tkinter import messagebox
from PIL import ImageTk

def login():
    if usernameentry.get()=='' or passwordentry.get=='':
        messagebox.showerror('Error 404!!','Fields cannot be empty')
    elif usernameentry.get()=='sample' and passwordentry.get()=='1234':
        messagebox.showinfo('Success','Welcome!!')
        window.destroy()
        import sms

    else:
        messagebox.showerror('Error','Please enter correct Detials')


window=Tk()
window.geometry('1650x785+0+0')
window.title('Login System of Student Management System')
backgroundImage=ImageTk.PhotoImage(file='4893749_imresizer (1).jpg')
bgLable=Label(window,image=backgroundImage)
bgLable.place(x=0,y=0)

loginFrame=Frame(window,bg='white')
loginFrame.place(x=500 ,y=150)

loginImage=PhotoImage(file='graduated.png')

loginLable=Label(loginFrame ,image=loginImage)
loginLable.grid(row=0,column=0,columnspan=2,pady=10)

usernameImage=PhotoImage(file='user (1).png')
usernamelabel=Label(loginFrame,image=usernameImage,text='Username',compound=LEFT,font=('times new roman',20,'bold'),bg='white')
usernamelabel.grid(row=1,column=0,pady=5,padx=20)

usernameentry=Entry(loginFrame,font=('times new roman',20,'bold'),bd=5)
usernameentry.grid(row=1,column=1,pady=5,padx=20)

passwordImage=PhotoImage(file='lock (1).png')
passwordlabel=Label(loginFrame,image=passwordImage,text='Password',compound=LEFT,font=('times new roman',20,'bold'),bg='white')
passwordlabel.grid(row=2,column=0,pady=1,padx=1)

passwordentry=Entry(loginFrame,font=('times new roman',20,'bold'),bd=5)
passwordentry.grid(row=2,column=1,pady=5,padx=20)

loginButton=Button(loginFrame,text='Login',font=('times new roman',14,'bold'),width=15,fg='white',bg='cornflowerblue',activebackground='cornflowerblue',activeforeground='white',cursor='hand2',command=login)
loginButton.grid(row=3,column=1,pady=10)


window.mainloop()
