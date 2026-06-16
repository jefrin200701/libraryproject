import tkinter as tk
from tkinter.ttk import Treeview
from tkinter import*
import mysql.connector
from tkinter.ttk import Combobox
from tkcalendar import DateEntry
from PIL import Image, ImageTk,ImageDraw,ImageFont,ImageOps
top=tk.Tk()
top.geometry("1500x1500")
top.title("LIBRARY MANAGEMENT SYSTEM")
bg_color="darkblue"
def admin():
    def message_box(message):
        message_box_fm=tk.Frame(admin,highlightbackground=bg_color,highlightthickness=3)
        close_btn=tk.Button(message_box_fm,text='X',bd=0,font=('Bold,13'),fg=bg_color,command=lambda:message_box_fm.destroy())
        close_btn.place(x=290,y=5)
        message_lb=tk.Label(message_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=50)
        message_box_fm.place(x=50,y=120,width=320,height=200)
    def Admin_Login():
        if e1.get()=='' or e2.get()=='':
            message_box(message="Enter Fill details")
        elif e1.get()=='admin' and e2.get()=='admin':
            message_box(message="Login Successfully")
            admin.update()
            admin.destroy()
            library_page()       
        else:
            message_box(message="username and \n password is not match")
    def adm_log():
        admin.destroy()
        login_page()
 
    admin=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    admin.pack(pady=30)
    admin.pack_propagate(False)
    admin.config(width=450,height=500)
    admin_label=Label(admin,text="Admin Login Page",height=2,width=20,fg='red',font=('times',25,'bold')).place(x=20,y=50)
    name=Label(admin,text="Username",fg='darkblue',height=2,width=20,font=('times',20,'bold')).place(x=50,y=120)
    password=Label(admin,text="Password",fg='darkblue',height=2,width=20,font=('times',20,'bold')).place(x=50,y=200)
    submitbtn=Button(admin,text="Login",width=20,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=adm_log).place(x=50,y=330)
    submitbtn=Button(admin,text="Admin",width=23,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=Admin_Login).place(x=230,y=330)
    e1=tk.Entry(admin,fg='darkblue',width=17,font=('times',20))
    e1.place(x=100,y=180)
    e2=tk.Entry(admin,fg='darkblue',width=17,font=('times',20),show="*")
    e2.place(x=100,y=270)
admin()

def library_page():
    mydb=mysql.connector.connect(host="localhost",user="root",database="managementlibrary")
    mycursor=mydb.cursor()
    def message_box(message):
        message_box_fm=tk.Frame(library,highlightbackground=bg_color,highlightthickness=3)
        close_btn=tk.Button(message_box_fm,text='X',bd=0,font=('Bold,13'),fg=bg_color,command=lambda:message_box_fm.destroy())
        close_btn.place(x=290,y=5)
        message_lb=tk.Label(message_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=50)
        message_box_fm.place(x=50,y=120,width=320,height=200)
        
    def confirmation_box(message):
        answer=tk.BooleanVar()
        answer.set(False)
        def action(ans):
            answer.set(ans)
            confirmation_box_fm.destroy()
        confirmation_box_fm=tk.Frame(library,highlightbackground=bg_color,highlightthickness=3)
        message_lb=tk.Label(confirmation_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=20)
        Cancel_btn=tk.Button(confirmation_box_fm,text="Cancel",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(False))
        Cancel_btn.place(x=50,y=160,width=80)
        yes_btn=tk.Button(confirmation_box_fm,text="Yes",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(True))
        yes_btn.place(x=190,y=160,width=80)
        confirmation_box_fm.place(x=100,y=120,width=320,height=220)
        top.wait_window(confirmation_box_fm)
        return answer.get()

    def logout():
        confirm=confirmation_box(message='Do You want to \n Logout Your Account?')
        if confirm:
            library.destroy()
            login_page()
    
    def clear_Entries():

        e1.delete(0,END)
        e2.delete(0,END)
        e3.delete(0,END)

    def init_database():   
        sql="insert into librarian_data(LName,LPhone,Lpaswd)Values(%s,%s,%s)"
        val=(e1.get(),e2.get(),e3.get())
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='Details Stored Successfully')
        display_librariandata()
    def display_librariandata():  
        sql='select * from librarian_data'
        mycursor.execute(sql)
        fetched_data=mycursor.fetchall()
        Lidetails.delete(*Lidetails.get_children())
        for data in fetched_data:
            datalist=list(data)
            Lidetails.insert('',END,values=datalist)
    def displaySelectedItem(a):
        clear_Entries()  # Clear existing entries
        
        selected_items = Lidetails.selection()  # Get the selected items
        # Check if any item is selected
        if not selected_items:
            message_box(message='item selected.')
            return  # Exit if no item is selected

        selecteditem = selected_items[0]  # Get the first selected item

        # Set values in the Entry and ComboBox widgets
        e1.insert(0, Lidetails.item(selecteditem)['values'][1])  # Assuming this is the name
        e2.insert(0,Lidetails.item(selecteditem)['values'][2])        # insert value for sdep_combo
        e3.insert(0,Lidetails.item(selecteditem)['values'][3])         # insert value for sem_combo


    def update(): 
        selecteditem = Lidetails.selection()[0]
        library_id = Lidetails.item(selecteditem)['values'][0]      
        sql='update librarian_data set LName=%s,LPhone=%s,Lpaswd=%s where Lid=%s'
        val=(e1.get(),e2.get(),e3.get(),library_id)
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='update Successfully')

        display_librariandata()

    def delete():
        selecteditem = Lidetails.selection()[0]
        library_id = Lidetails.item(selecteditem)['values'][0]
        sql=f"delete from librarian_data where Lid='{library_id}'"    
        mycursor.execute(sql)
        mydb.commit()
        message_box(message='delete Successfully')
        remove()
    def remove():
        selecteditem=Lidetails.selection()[0]
        Lidetails.delete(selecteditem)
    def delete(): 
        selecteditem = Lidetails.selection()[0]
        library_id = Lidetails.item(selecteditem)['values'][0]
        sql=f"delete from librarian_data where Lid='{library_id}'"    
        mycursor.execute(sql)
        mydb.commit()
        message_box(message='delete Successfully')
        remove()
    def remove():
        selecteditem=Lidetails.selection()[0]
        Lidetails.delete(selecteditem)

    library=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    library.pack(pady=30)
    library.pack_propagate(False)
    library.config(width=850,height=600)
    library_label=Label(library,text="Libraries Details",height=2,width=40,fg='red',font=('times',25,'bold')).place(x=3,y=20)
    name=Label(library,text="Name :",fg='darkblue',height=2,width=20,font=('times',20,'bold')).place(x=50,y=90)
    phone=Label(library,text="Phone :",fg='darkblue',height=2,width=20,font=('times',20,'bold')).place(x=50,y=140)
    password=Label(library,text="Password :",fg='darkblue',height=2,width=20,font=('times',20,'bold')).place(x=50,y=190)
    submitbtn=Button(library,text="Save",width=15,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=init_database).place(x=100,y=270)
    submitbtn=Button(library,text="Edit",width=15,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=update).place(x=240,y=270)
    submitbtn=Button(library,text="Delete",width=15,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=delete).place(x=380,y=270)
    submitbtn=Button(library,text="Reset",width=15,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=clear_Entries).place(x=520,y=270)
    submitbtn=Button(library,text="Logout",width=15,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=logout).place(x=660,y=270)
    e1=tk.Entry(library,fg='darkblue',width=17,font=('times',20))
    e1.place(x=290,y=110)
    e2=tk.Entry(library,fg='darkblue',width=17,font=('times',20))
    e2.place(x=290,y=160)
    e3=tk.Entry(library,fg='darkblue',width=17,font=('times',20),show="*")
    e3.place(x=290,y=210)
    Lidetails=Treeview(library,columns=('LId','LName','LPhone','Lpaswd'))
    Lidetails.heading('LId',text='LId')
    Lidetails.heading('LName',text='LName')
    Lidetails.heading('LPhone',text='LPhone')
    Lidetails.heading('Lpaswd',text='Lpaswd')
    Lidetails.column('LId',width=100,anchor=tk.W)
    Lidetails.column('LName',width=100,anchor=tk.W)
    Lidetails.column('LPhone',width=100,anchor=tk.W)
    Lidetails.column('Lpaswd',width=100,anchor=tk.W)
    Lidetails.config(show='headings')
    Lidetails.bind("<<TreeviewSelect>>",displaySelectedItem)
    Lidetails.place(x=90,y=330,width=700,height=250)
    
    scrollBarx=Scrollbar(Lidetails,orient=HORIZONTAL)
    scrollBary=Scrollbar(Lidetails,orient=VERTICAL)
    scrollBarx.pack(side=BOTTOM,fill=X)
    scrollBary.pack(side=RIGHT,fill=Y)
    xscrollcommand=scrollBarx.set
    yscrollcommand=scrollBary.set

    display_librariandata()
# library_page() 

def login_page():
    mydb=mysql.connector.connect(host="localhost",user="root",database="managementlibrary")
    mycursor=mydb.cursor()
    def admin_load():
        login.destroy()
        admin()
    def message_box(message):
        message_box_fm=tk.Frame(login,highlightbackground=bg_color,highlightthickness=3)
        close_btn=tk.Button(message_box_fm,text='X',bd=0,font=('Bold,13'),fg=bg_color,command=lambda:message_box_fm.destroy())
        close_btn.place(x=290,y=5)
        message_lb=tk.Label(message_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=50)
        message_box_fm.place(x=100,y=120,width=320,height=200)
    def check_valid_password():
        try:
            # Ensure the connection is still open
            if not mydb.is_connected():
                mydb.connect()

            mycursor = mydb.cursor()
            query = "SELECT * FROM librarian_data WHERE LName= %s AND Lpaswd = %s"
            val=( e1.get(), e2.get())
            mycursor.execute(query,val)
            result = mycursor.fetchone()
            
            if result:
                message_box(message='Login Successfully')
                login.destroy()
                login.update()
                welcome_page()
            else:
                message_box(message='Invalid user and password')
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            if mycursor:
                mycursor.close()
            

    login=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    login.pack(pady=30)
    login.pack_propagate(False)
    login.config(width=450,height=500)
    login_label=Label(login,text="User Login Page",height=2,width=20,fg='red',font=('times',25,'bold')).place(x=20,y=50)
    name=tk.Label(login,text="Username",fg='darkblue',height=2,width=20,font=('times',20,'bold')).place(x=50,y=120)
    password=tk.Label(login,text="Password",fg='darkblue',height=2,width=20,font=('times',20,'bold')).place(x=50,y=200)
    submitbtn=tk.Button(login,text="Login",width=20,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=check_valid_password).place(x=50,y=330)
    submitbtn=tk.Button(login,text="Admin",width=23,fg='white',bg='darkblue',activeforeground="black",activebackground="white",pady=10,font=('times',10,'bold'),command=admin_load).place(x=230,y=330)
    e1=tk.Entry(login,fg='darkblue',width=17,font=('times',20))
    e1.place(x=100,y=180)
    e2=tk.Entry(login,fg='darkblue',width=17,font=('times',20),show="*")
    e2.place(x=100,y=270)
# login_page()

def welcome_page():
    welcome_page=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    welcome_page.pack(pady=30)
    welcome_page.pack_propagate(False)
    welcome_page.config(width=1158,height=410)

     # bg_color='darkblue'
    def confirmation_box(message):
        answer=tk.BooleanVar()
        answer.set(False)
        def action(ans):
            answer.set(ans)
            confirmation_box_fm.destroy()

        confirmation_box_fm=tk.Frame(welcome_page,highlightbackground=bg_color,highlightthickness=3,bg='pink')
        message_lb=tk.Label(confirmation_box_fm,text=message,font=('Bold',15),bg='pink',fg='red')
        message_lb.pack(pady=20)
        Cancel_btn=tk.Button(confirmation_box_fm,text="Cancel",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(False))
        Cancel_btn.place(x=50,y=160,width=80)
        yes_btn=tk.Button(confirmation_box_fm,text="Yes",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(True))
        yes_btn.place(x=190,y=160,width=80)
        confirmation_box_fm.place(x=400,y=120,width=320,height=220)
        top.wait_window(confirmation_box_fm)
        return answer.get()
    def logout():
        confirm=confirmation_box(message='Do You want to \n Logout Your Account?')
        if confirm:
            welcome_page.destroy()
            login_page()
    def student_pg():
        confirm=confirmation_box(message='Do You want to \n Student page?')
        if confirm:
            welcome_page.destroy()
            student_page()

    def book_pg():
        confirm=confirmation_box(message='Do You want to \n Book page?')
        if confirm:
            welcome_page.destroy()
            book_page()

    def issuebook_pg():
        confirm=confirmation_box(message='Do You want to \n issue Book page?')
        if confirm:
            welcome_page.destroy()
            issuebook_page()

    def returnbook_pg():
        confirm=confirmation_box(message='Do You want to \n Return Book page?')
        if confirm:
            welcome_page.destroy()
            returnbook_page()                        

    heading_lb=tk.Label(welcome_page,text="Welcome To Library Page",font=('Bold',30),fg='darkblue',bg='pink')
    heading_lb.place(x=0,y=0,width=1150)
   

    add_img=ImageTk.PhotoImage(file='./Images/students.jpg')

    student_card_lb=tk.Button(welcome_page,image=add_img,bd=0)
    student_card_lb.place(x=100,y=100,width=200,height=150)

    student_card_lb.image_names=add_img
    but_1=tk.Button(welcome_page,bg=bg_color,text="Student",fg='white',font=('Bold',15),bd=0,command=student_pg)
    but_1.place(x=100,y=250,width=200)


    add_img1=ImageTk.PhotoImage(file='./Images/books.jpg')
    student_card_lb=tk.Button(welcome_page,image=add_img1,bd=0)
    student_card_lb.place(x=350,y=100,width=200,height=150)
    student_card_lb.image_names=add_img1
    but_1=tk.Button(welcome_page,bg=bg_color,text="Books",fg='white',font=('Bold',15),bd=0,command=book_pg)
    but_1.place(x=350,y=250,width=200)

    add_img2=ImageTk.PhotoImage(file='./Images/issues.jpg')
    student_card_lb=tk.Button(welcome_page,image=add_img2,bd=0)
    student_card_lb.place(x=600,y=100,width=200,height=150)
    student_card_lb.image_names=add_img2
    but_1=tk.Button(welcome_page,bg=bg_color,text="Issue",fg='white',font=('Bold',15),bd=0,command=issuebook_pg)
    but_1.place(x=600,y=250,width=200)


    add_img3=ImageTk.PhotoImage(file='./Images/return.jpg')
    student_card_lb=tk.Button(welcome_page,image=add_img3,bd=0)
    student_card_lb.place(x=850,y=100,width=200,height=150)

    student_card_lb.image_names=add_img3
    but_1=tk.Button(welcome_page,bg=bg_color,text="Return",fg='white',font=('Bold',15),bd=0,command=returnbook_pg)
    but_1.place(x=850,y=250,width=200)
    footer_lb=tk.Button(welcome_page,text="Back to Login Page",font=('Bold',20),fg='darkblue',bg='pink',bd=0,command=logout)
    footer_lb.place(x=0,y=350,width=1150)

# welcome_page()
def student_page():
    student_page=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    student_page.pack(pady=30)
    student_page.pack_propagate(False)
    student_page.config(width=700,height=570)
    mydb=mysql.connector.connect(host="localhost",user="root",database="managementlibrary")
    mycursor=mydb.cursor()
    heading_lb=tk.Label(student_page,text="Student Details",font=('Bold',30),fg='red')
    heading_lb.place(x=200,y=30)
    def confirmation_box(message):
        answer=tk.BooleanVar()
        answer.set(False)
        def action(ans):
            answer.set(ans)
            confirmation_box_fm.destroy()

        confirmation_box_fm=tk.Frame(student_page,highlightbackground=bg_color,highlightthickness=3)
        message_lb=tk.Label(confirmation_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=20)
        Cancel_btn=tk.Button(confirmation_box_fm,text="Cancel",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(False))
        Cancel_btn.place(x=50,y=160,width=80)
        yes_btn=tk.Button(confirmation_box_fm,text="Yes",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(True))
        yes_btn.place(x=190,y=160,width=80)
        confirmation_box_fm.place(x=100,y=120,width=320,height=220)
        top.wait_window(confirmation_box_fm)
        return answer.get()
    def message_box(message):
        message_box_fm=tk.Frame(student_page,highlightbackground=bg_color,highlightthickness=3)
        close_btn=tk.Button(message_box_fm,text='X',bd=0,font=('Bold,13'),fg=bg_color,command=lambda:message_box_fm.destroy())
        close_btn.place(x=290,y=5)
        message_lb=tk.Label(message_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=50)
        message_box_fm.place(x=100,y=120,width=320,height=200)

         
        
    def logout():
        student_page.destroy()
        welcome_page()

    def init_database():    
        sql="insert into studentdetail(SName,SDepartment,Ssem,Sphone) Values(%s,%s,%s,%s)"
        val=(sname_ent.get(),sdep_combo.get(),sem_combo.get(),phone_ent1.get())
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='Details Stored Successfully')

        display_studentdata()
    def on_treeview_click(event):
        # Get the selected item from the treeview
        selected_item = Lidetails.selection()
        if selected_item:
            # Get the values of the selected item
            item_values = Lidetails.item(selected_item)['values']
            
            # Set the value in the first ComboBox (sdep_combo)
            sdep_combo.set(item_values[2])  # Value from the first column
            # Set the value in the second ComboBox (sem_combo)
            sem_combo.set(item_values[3])
    
    def display_studentdata():   
        sql='select * from studentdetail'
        mycursor.execute(sql)
        fetched_data=mycursor.fetchall()
        Lidetails.delete(*Lidetails.get_children())
        for data in fetched_data:
            datalist=list(data)
            Lidetails.insert('',END,values=datalist)



    def displaySelectedItem(a):
        clear_Entries()  # Clear existing entries
        
        selected_items = Lidetails.selection()  # Get the selected items
        # Check if any item is selected
        if not selected_items:
            message_box(message='item selected.')
            return  # Exit if no item is selected

        selecteditem = selected_items[0]  # Get the first selected item

        # Set values in the Entry and ComboBox widgets
        sname_ent.insert(0, Lidetails.item(selecteditem)['values'][1])  # Assuming this is the name
        sdep_combo.set(Lidetails.item(selecteditem)['values'][2])        # Set value for sdep_combo
        sem_combo.set(Lidetails.item(selecteditem)['values'][3])         # Set value for sem_combo
        phone_ent1.insert(0, Lidetails.item(selecteditem)['values'][4])  # Assuming this is the phone


    def clear_Entries():
        # sid_ent.delete(0,END)
        sname_ent.delete(0,END)
        sdep_combo.set('')  # Resetting the ComboBox
        sem_combo.set('') 
        phone_ent1.delete(0,END)

    def update():
        # Assuming you have a way to get the selected student's ID
        selecteditem = Lidetails.selection()[0]
        student_id = Lidetails.item(selecteditem)['values'][0]  # Assuming ID is in the first column

        # Prepare SQL update statement
        sql = 'UPDATE studentdetail SET SName=%s, SDepartment=%s, Ssem=%s, Sphone=%s WHERE SId=%s'
        val = (sname_ent.get(), sdep_combo.get(), sem_combo.get(), phone_ent1.get(), student_id)
        
        # Execute the query
        mycursor.execute(sql, val)
        mydb.commit()

        message_box(message='Update Successful')

        # display_studentdata()  # Refresh the displayed data

        display_studentdata()
    def delete():
        selecteditem = Lidetails.selection()[0]
        student_id = Lidetails.item(selecteditem)['values'][0]
        sql=f"delete from studentdetail where SId='{student_id}'"
        mycursor.execute(sql)
        mydb.commit()
        message_box(message='delete Successfully')
        remove()
    def remove():
        selecteditem=Lidetails.selection()[0]
        Lidetails.delete(selecteditem)

    class_list=['B.Com','BA','MBA','Bsc ComputerScience','BBA','MCA']
    class_list2=['First Semester','Second Semester','Third Semester','Fourth Semester','Fifth Semester','Sixth Semester']
    def remove_highlight_warning(entry):
        if entry['highlightbackground']!='gray':
            if entry.get()!='':
                entry.config(highlightcolor=bg_color,highlightbackground='gray')

    sname_lbl=tk.Label(student_page,text="Name:",font=('Bold',18),fg=bg_color)
    sname_lbl.place(x=100,y=150)
    sname_ent=tk.Entry(student_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    sname_ent.place(x=250,y=150)
    sdep_lb2=tk.Label(student_page,text="Department:",font=('Bold',18),fg=bg_color)
    sdep_lb2.place(x=100,y=200)

    sdep_combo=Combobox(student_page,font=('Bold',15),justify=tk.CENTER,state='readonly',value=class_list)
    sdep_combo.place(x=250,y=200)
    sdep_combo.bind('<KeyRelease>',lambda e:remove_highlight_warning(entry=sdep_combo))



    sem_lb2=tk.Label(student_page,text="Semester:",font=('Bold',18),fg=bg_color)
    sem_lb2.place(x=100,y=250)

    sem_combo=Combobox(student_page,font=('Bold',15),justify=tk.CENTER,state='readonly',value=class_list2)
    sem_combo.place(x=250,y=250)
    sem_combo.bind('<KeyRelease>',lambda e:remove_highlight_warning(entry=sem_combo))


    id_num_lb3=tk.Label(student_page,text="Phone:",font=('Bold',18),fg=bg_color)
    id_num_lb3.place(x=100,y=300)
    phone_ent1=tk.Entry(student_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    phone_ent1.place(x=250,y=300)
    but_1=tk.Button(student_page,bg=bg_color,text="Save",fg='white',font=('Bold',15),bd=0,command=init_database)
    but_1.place(x=80,y=350,width=100)
    but_2=tk.Button(student_page,bg=bg_color,text="Edit",fg='white',font=('Bold',15),bd=0,command=update)
    but_2.place(x=200,y=350,width=100)
    but_3=tk.Button(student_page,bg=bg_color,text="Delete",fg='white',font=('Bold',15),bd=0,command=delete)
    but_3.place(x=320,y=350,width=100)
    but_4=tk.Button(student_page,bg=bg_color,text="Reset",fg='white',font=('Bold',15),bd=0,command=clear_Entries)
    but_4.place(x=440,y=350,width=100)
    but_5=tk.Button(student_page,bg=bg_color,text="Logout",fg='white',font=('Bold',15),bd=0,command=logout)

    but_5.place(x=560,y=350,width=100)
    student_list=tk.Label(student_page,text="Student List",font=('Bold',20),fg='red')
    student_list.place(x=250,y=400)
    Lidetails=Treeview(student_page,columns=('SId','SName','SDepartment','Ssem','Sphone'))
    Lidetails.heading('SId',text='SId')
    Lidetails.heading('SName',text='SName')
    Lidetails.heading('SDepartment',text='SDepartment')
    Lidetails.heading('Ssem',text='Ssem')
    Lidetails.heading('Sphone',text='Sphone')
    Lidetails.column('SId',width=100,anchor=tk.W)
    Lidetails.column('SName',width=100,anchor=tk.W)
    Lidetails.column('SDepartment',width=100,anchor=tk.W)
    Lidetails.column('Ssem',width=100,anchor=tk.W)
    Lidetails.column('Sphone',width=100,anchor=tk.W)
    Lidetails.config(show='headings')
    Lidetails.bind("<<TreeviewSelect>>",displaySelectedItem)
    Lidetails.bind("<ButtonRelease-1>",on_treeview_click)

    Lidetails.place(x=50,y=450,width=600,height=100)

    scrollBarx=Scrollbar(Lidetails,orient=HORIZONTAL)
    scrollBary=Scrollbar(Lidetails,orient=VERTICAL)
    scrollBarx.pack(side=BOTTOM,fill=X)
    scrollBary.pack(side=RIGHT,fill=Y)
    xscrollcommand=scrollBarx.set
    yscrollcommand=scrollBary.set

    display_studentdata()

# student_page()

def book_page():
    book_page=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    book_page.pack(pady=30)
    book_page.pack_propagate(False)
    book_page.config(width=700,height=610)
    heading_lb=tk.Label(book_page,text="Book Details",font=('Bold',30),fg='red')
    heading_lb.place(x=200,y=30)
    mydb=mysql.connector.connect(host="localhost",user="root",database="managementlibrary")
    mycursor=mydb.cursor()
    def confirmation_box(message):
        answer=tk.BooleanVar()
        answer.set(False)
        def action(ans):
            answer.set(ans)
            confirmation_box_fm.destroy()

        confirmation_box_fm=tk.Frame(book_page,highlightbackground=bg_color,highlightthickness=3)
        message_lb=tk.Label(confirmation_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=20)
        Cancel_btn=tk.Button(confirmation_box_fm,text="Cancel",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(False))
        Cancel_btn.place(x=50,y=160,width=80)
        yes_btn=tk.Button(confirmation_box_fm,text="Yes",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(True))
        yes_btn.place(x=190,y=160,width=80)
        confirmation_box_fm.place(x=100,y=120,width=320,height=220)
        top.wait_window(confirmation_box_fm)
        return answer.get()
    def message_box(message):
        message_box_fm=tk.Frame(book_page,highlightbackground=bg_color,highlightthickness=3)
        close_btn=tk.Button(message_box_fm,text='X',bd=0,font=('Bold,13'),fg=bg_color,command=lambda:message_box_fm.destroy())
        close_btn.place(x=290,y=5)
        message_lb=tk.Label(message_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=50)
        message_box_fm.place(x=100,y=120,width=320,height=200)

    def logout():
        confirm=confirmation_box(message='Do You want to \n Logout Your Account?')
        if confirm:
            book_page.destroy()
            welcome_page()
           
    def clear_Entries():
        bnmae_ent.delete(0,END)
        bauthor_ent.delete(0,END)
        bpublisher_ent.delete(0,END)
        bprice_ent.delete(0,END)
        bquantity_ent.delete(0,END)
    def init_database():    
        sql="insert into books(BName,BAuthor,BPublisher,BPrice,BQuantity) Values(%s,%s,%s,%s,%s)"
        val=(bnmae_ent.get(),bauthor_ent.get(),bpublisher_ent.get(),bprice_ent.get(),bquantity_ent.get())
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='Details Stored Successfully')
        display_booksdata()
    def display_booksdata():   
        sql='select * from books'
        mycursor.execute(sql)
        fetched_data=mycursor.fetchall()
        Lidetails.delete(*Lidetails.get_children())
        for data in fetched_data:
            datalist=list(data)
            Lidetails.insert('',END,values=datalist)

    def displaySelectedItem(a):
        clear_Entries()  # Clear existing entries
        
        selected_items = Lidetails.selection()  # Get the selected items
        # Check if any item is selected
        if not selected_items:
            message_box(message='item selected.')
            return  # Exit if no item is selected

        selecteditem = selected_items[0]  # Get the first selected item

        # Set values in the Entry and ComboBox widgets
        bnmae_ent.insert(0, Lidetails.item(selecteditem)['values'][0])  # Assuming this is the name
        bauthor_ent.insert(0,Lidetails.item(selecteditem)['values'][1])        # insert value for sdep_combo
        bpublisher_ent.insert(0,Lidetails.item(selecteditem)['values'][2])         # insert value for sem_combo
        bprice_ent.insert(0,Lidetails.item(selecteditem)['values'][3])         # insert value for sem_combo
        bquantity_ent.insert(0,Lidetails.item(selecteditem)['values'][4])         # insert value for sem_combo

    def update():
        selecteditem = Lidetails.selection()[0]
        book_id = Lidetails.item(selecteditem)['values'][0] 
    
        sql='update books set BName=%s,BAuthor=%s,BPublisher=%s,BPrice=%s,BQuantity=%s where Bid=%s'
        val=(bnmae_ent.get(),bauthor_ent.get(),bpublisher_ent.get(),bprice_ent.get(),bquantity_ent.get(),book_id)
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='update Successfully')

        display_booksdata()


    def delete():
        selecteditem = Lidetails.selection()[0]
        library_id = Lidetails.item(selecteditem)['values'][0]
        sql=f"delete from books where Bid='{library_id}'"    
        mycursor.execute(sql)
        mydb.commit()
        message_box(message='delete Successfully')
        remove()
    def remove():
        selecteditem=Lidetails.selection()[0]
        Lidetails.delete(selecteditem)

    bname_lbl=tk.Label(book_page,text="Name:",font=('Bold',18),fg=bg_color)
    bname_lbl.place(x=100,y=100)
    bnmae_ent=tk.Entry(book_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    bnmae_ent.place(x=250,y=100)
    bauthor_lbl=tk.Label(book_page,text="Author:",font=('Bold',18),fg=bg_color)
    bauthor_lbl.place(x=100,y=150)

    bauthor_ent=Entry(book_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    bauthor_ent.place(x=250,y=150)

    bpublisher_lbl=tk.Label(book_page,text="Publisher:",font=('Bold',18),fg=bg_color)
    bpublisher_lbl.place(x=100,y=200)

    bpublisher_ent=Entry(book_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    bpublisher_ent.place(x=250,y=200)


    bprice_lbl=tk.Label(book_page,text="Price:",font=('Bold',18),fg=bg_color)
    bprice_lbl.place(x=100,y=250)

    bprice_ent=tk.Entry(book_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    bprice_ent.place(x=250,y=250)
    bquantity_lbl=tk.Label(book_page,text="Quantity:",font=('Bold',18),fg=bg_color)
    bquantity_lbl.place(x=100,y=300)
    bquantity_ent=tk.Entry(book_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    bquantity_ent.place(x=250,y=300)
    but_1=tk.Button(book_page,bg=bg_color,text="Save",fg='white',font=('Bold',15),bd=0,command=init_database)
    but_1.place(x=80,y=350,width=100)
    but_2=tk.Button(book_page,bg=bg_color,text="Edit",fg='white',font=('Bold',15),bd=0,command=update)
    but_2.place(x=200,y=350,width=100)
    but_3=tk.Button(book_page,bg=bg_color,text="Delete",fg='white',font=('Bold',15),bd=0,command=delete)
    but_3.place(x=320,y=350,width=100)
    but_4=tk.Button(book_page,bg=bg_color,text="Reset",fg='white',font=('Bold',15),bd=0,command=clear_Entries)
    but_4.place(x=440,y=350,width=100)
    but_5=tk.Button(book_page,bg=bg_color,text="Logout",fg='white',font=('Bold',15),bd=0,command=logout)
    but_5.place(x=560,y=350,width=100)
    student_list=tk.Label(book_page,text="Book List:",font=('Bold',18),fg='red')
    student_list.place(x=290,y=400)
    Lidetails=Treeview(book_page,columns=('Bid','BName','BAuthor','BPublisher','BPrice','BQuantity'))
    Lidetails.heading('Bid',text='Bid')
    Lidetails.heading('BName',text='BName')
    Lidetails.heading('BAuthor',text='BAuthor')
    Lidetails.heading('BPublisher',text='BPublisher')
    Lidetails.heading('BPrice',text='BPrice')
    Lidetails.heading('BQuantity',text='BQuantity')
    Lidetails.column('Bid',width=100,anchor=tk.W)
    Lidetails.column('BName',width=100,anchor=tk.W)
    Lidetails.column('BAuthor',width=100,anchor=tk.W)
    Lidetails.column('BPublisher',width=100,anchor=tk.W)
    Lidetails.column('BPrice',width=100,anchor=tk.W)
    Lidetails.column('BQuantity',width=100,anchor=tk.W)
    Lidetails.config(show='headings')
    Lidetails.bind("<<TreeviewSelect>>",displaySelectedItem)
    Lidetails.place(x=50,y=450,width=600,height=150)

    scrollBarx=Scrollbar(Lidetails,orient=HORIZONTAL)
    scrollBary=Scrollbar(Lidetails,orient=VERTICAL)
    scrollBarx.pack(side=BOTTOM,fill=X)
    scrollBary.pack(side=RIGHT,fill=Y)
    xscrollcommand=scrollBarx.set
    yscrollcommand=scrollBary.set


    # student_class_btn=Combobox(add_account_pg,font=('Bold',15),state='readonly',value=class_list)
    # student_class_btn.place(x=5,y=470,width=180,height=30)
    # student_class_btn.bind('<KeyRelease>',lambda e:remove_highlight_warning(entry=student_class_btn))

    display_booksdata()
# book_page()

def issuebook_page():
    issuebook_page=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    issuebook_page.pack(pady=30)
    issuebook_page.pack_propagate(False)
    issuebook_page.config(width=700,height=610)
    mydb=mysql.connector.connect(host="localhost",user="root",database="managementlibrary")
    mycursor=mydb.cursor()
    selected=StringVar()
    heading_lb=tk.Label(issuebook_page,text="Issue Details",font=('Bold',30),fg='red')
    heading_lb.place(x=250,y=30)
    def confirmation_box(message):
        answer=tk.BooleanVar()
        answer.set(False)
        def action(ans):
            answer.set(ans)
            confirmation_box_fm.destroy()
        confirmation_box_fm=tk.Frame(issuebook_page,highlightbackground=bg_color,highlightthickness=3)
        message_lb=tk.Label(confirmation_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=20)
        Cancel_btn=tk.Button(confirmation_box_fm,text="Cancel",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(False))
        Cancel_btn.place(x=50,y=160,width=80)
        yes_btn=tk.Button(confirmation_box_fm,text="Yes",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(True))
        yes_btn.place(x=190,y=160,width=80)
        confirmation_box_fm.place(x=100,y=120,width=320,height=220)
        top.wait_window(confirmation_box_fm)
        return answer.get()

    def init_database():    
        sql="insert into issuebooks(Stid,StName,Bookid,BookName,issueDate) Values(%s,%s,%s,%s,%s)"
        val=(sid_comb.get(),sname_ent.get(),Bid_combo.get(),bname_ent1.get(),issue_date.get())
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='Details Stored Successfully')
        display_librariandata()

    def display_librariandata():   
        sql='select * from issuebooks'
        mycursor.execute(sql)
        fetched_data=mycursor.fetchall()
        Lidetails.delete(*Lidetails.get_children())
        for data in fetched_data:
            datalist=list(data)
            Lidetails.insert('',END,values=datalist)


    def displaySelectedItem(a):
        clear_Entries()  # Clear existing entries
        
        selected_items = Lidetails.selection()  # Get the selected items
        # Check if any item is selected
        if not selected_items:
            message_box(message='item selected.')
            return  # Exit if no item is selected

        selecteditem = selected_items[0]  # Get the first selected item

        # Set values in the Entry and ComboBox widgets
        sid_comb.insert(0, Lidetails.item(selecteditem)['values'][1])  # Assuming this is the name
        sname_ent.insert(0, Lidetails.item(selecteditem)['values'][2])  # Assuming this is the name
        Bid_combo.insert(0,Lidetails.item(selecteditem)['values'][3])        # insert value for sdep_combo
        bname_ent1.insert(0,Lidetails.item(selecteditem)['values'][4])   
        issue_date.insert(0,Lidetails.item(selecteditem)['values'][5])   
    def update():
        selecteditem = Lidetails.selection()[0]
        issue_id = Lidetails.item(selecteditem)['values'][0]     
        sql="update issuebooks set Stid=%s,StName=%s,Bookid=%s,BookName=%s,issueDate=%s where Idnum=%s"
        val=(sid_comb.get(),sname_ent.get(),Bid_combo.get(),bname_ent1.get(),issue_date.get(),issue_id) 
    
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='update Successfully')

        display_librariandata()
    def message_box(message):
        message_box_fm=tk.Frame(issuebook_page,highlightbackground=bg_color,highlightthickness=3)
        close_btn=tk.Button(message_box_fm,text='X',bd=0,font=('Bold,13'),fg=bg_color,command=lambda:message_box_fm.destroy())
        close_btn.place(x=290,y=5)
        message_lb=tk.Label(message_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=50)
        message_box_fm.place(x=100,y=120,width=320,height=200)
    def logout():
        confirm=confirmation_box(message='Do You want to \n Logout Your Account?')
        if confirm:
            issuebook_page.destroy()
            welcome_page()
            
    options=[]
    options1=[]
    sname=StringVar()
    bname=StringVar()
    sql="select SId  from studentdetail"
    mycursor.execute(sql)
    ids=mycursor.fetchall()
    for i in ids:
        options.append(str(i[0]))
    def booksid_load():
        sql="select Bid from books"
        mycursor.execute(sql)
        options=mycursor.fetchall()
        Bid_combo['values']=[row[0] for row in options]
        if options:
                Bid_combo.current(0)
        mydb.commit()
    def clear_Entries():
        sid_comb.set('')
        Bid_combo.set('')
        sname_ent.delete(0,END)
        bname_ent1.delete(0,END)
        issue_date.delete(0,'end')
        
    def update_entry(e):
        option=sid_comb.get()
        cid=option[0]
        query="select * from studentdetail where SId=%s"
        mycursor.execute(query,(cid,))
        rows=mycursor.fetchall()
        # print(rows)
        for i in rows:
            sname.set(i[1])
    def update_entry1(e):
        option=Bid_combo.get()
        cid=option[0]
        query="select * from books where Bid=%s"
        mycursor.execute(query,(cid,))
        rows=mycursor.fetchall()
        # print(rows)
        for i in rows:
            bname.set(i[1])   
    opts=StringVar()
    id_num_lb1=tk.Label(issuebook_page,text="StudentId:",font=('Bold',18),fg=bg_color)
    id_num_lb1.place(x=100,y=100)
    sid_comb=Combobox(issuebook_page,font=('Bold',15),justify=tk.CENTER,textvariable=opts)
    sid_comb.place(x=250,y=100)
    sid_comb['values']=options
    sid_comb.bind("<<ComboboxSelected>>", update_entry)

    id_num_lb2=tk.Label(issuebook_page,text="Name:",font=('Bold',18),fg=bg_color)
    id_num_lb2.place(x=100,y=150)

    sname_ent=Entry(issuebook_page,font=('Bold',15),fg=bg_color,textvariable=sname)
    sname_ent.place(x=250,y=150)

    id_num_lb2=tk.Label(issuebook_page,text="BookId:",font=('Bold',18),fg=bg_color)
    id_num_lb2.place(x=100,y=200)

    Bid_combo=Combobox(issuebook_page,font=('Bold',15))
    Bid_combo.place(x=250,y=200)
    Bid_combo['values']=options1
    Bid_combo.bind("<<ComboboxSelected>>", update_entry1)
    id_num_lb3=tk.Label(issuebook_page,text="BookName:",font=('Bold',18),fg=bg_color)
    id_num_lb3.place(x=100,y=250)
    bname_ent1=tk.Entry(issuebook_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER,textvariable=bname)
    bname_ent1.place(x=250,y=250)
    id_num_lb4=tk.Label(issuebook_page,text="Issue Date:",font=('Bold',18),fg=bg_color)
    id_num_lb4.place(x=100,y=300)

    issue_date=DateEntry(issuebook_page,selectmode='day',date_pattern='d/m/yy',font=('Bold',15),justify=tk.CENTER)

    issue_date.place(x=250,y=300,width=250)
    but_2=tk.Button(issuebook_page,bg=bg_color,text="Edit",fg='white',font=('Bold',15),bd=0,command=update)
    but_2.place(x=100,y=350,width=100)
    but_3=tk.Button(issuebook_page,bg=bg_color,text="Submit",fg='white',font=('Bold',15),bd=0,command=init_database)
    but_3.place(x=240,y=350,width=100)
    but_4=tk.Button(issuebook_page,bg=bg_color,text="Reset",fg='white',font=('Bold',15),bd=0,command=clear_Entries)
    but_4.place(x=380,y=350,width=100)
    but_5=tk.Button(issuebook_page,bg=bg_color,text="Logout",fg='white',font=('Bold',15),bd=0,command=logout)
    but_5.place(x=520,y=350,width=100)
    student_list=tk.Label(issuebook_page,text="Book Issued",font=('Bold',18),fg='red')
    student_list.place(x=290,y=400)
    Lidetails=Treeview(issuebook_page,columns=('Idnum','Stid','StName','Bookid','BookName','issueDate'))
    Lidetails.heading('Idnum',text='Idnum')
    Lidetails.heading('Stid',text='Stid')
    Lidetails.heading('StName',text='StName')
    Lidetails.heading('Bookid',text='Bookid')
    Lidetails.heading('BookName',text='BookName')
    Lidetails.heading('issueDate',text='issueDate')
    Lidetails.column('Idnum',width=100,anchor=tk.W)
    Lidetails.column('Stid',width=100,anchor=tk.W)
    Lidetails.column('StName',width=100,anchor=tk.W)
    Lidetails.column('Bookid',width=100,anchor=tk.W)
    Lidetails.column('BookName',width=100,anchor=tk.W)
    Lidetails.column('issueDate',width=100,anchor=tk.W)
    Lidetails.config(show='headings')
    Lidetails.bind("<<TreeviewSelect>>",displaySelectedItem)
    Lidetails.place(x=50,y=450,width=600,height=150)

    scrollBarx=Scrollbar(Lidetails,orient=HORIZONTAL)
    scrollBary=Scrollbar(Lidetails,orient=VERTICAL)
    scrollBarx.pack(side=BOTTOM,fill=X)
    scrollBary.pack(side=RIGHT,fill=Y)
    xscrollcommand=scrollBarx.set
    yscrollcommand=scrollBary.set
    display_librariandata()
    booksid_load()
# issuebook_page()

def returnbook_page():
    returnbook_page=tk.Frame(top,highlightbackground=bg_color,highlightthickness=3)
    returnbook_page.pack(pady=30)
    returnbook_page.pack_propagate(False)
    returnbook_page.config(width=1170,height=610)
    heading_lb=tk.Label(returnbook_page,text="Return Details",font=('Bold',30),fg='red')
    heading_lb.place(x=400,y=10)
    mydb=mysql.connector.connect(host="localhost",user="root",database="managementlibrary")
    mycursor=mydb.cursor()

    def confirmation_box(message):
        answer=tk.BooleanVar()
        answer.set(False)
        def action(ans):
            answer.set(ans)
            confirmation_box_fm.destroy()
        confirmation_box_fm=tk.Frame(returnbook_page,highlightbackground=bg_color,highlightthickness=3)
        message_lb=tk.Label(confirmation_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=20)
        Cancel_btn=tk.Button(confirmation_box_fm,text="Cancel",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(False))
        Cancel_btn.place(x=50,y=160,width=80)
        yes_btn=tk.Button(confirmation_box_fm,text="Yes",bg="darkblue",fg="White",font=('Bold',15),command=lambda:action(True))
        yes_btn.place(x=190,y=160,width=80)
        confirmation_box_fm.place(x=100,y=120,width=320,height=220)
        top.wait_window(confirmation_box_fm)
        return answer.get()

    def message_box(message):
        message_box_fm=tk.Frame(returnbook_page,highlightbackground=bg_color,highlightthickness=3)
        close_btn=tk.Button(message_box_fm,text='X',bd=0,font=('Bold,13'),fg=bg_color,command=lambda:message_box_fm.destroy())
        close_btn.place(x=290,y=5)
        message_lb=tk.Label(message_box_fm,text=message,font=('Bold',15))
        message_lb.pack(pady=50)
        message_box_fm.place(x=100,y=120,width=320,height=200)
        
    def clear_Entries():
        reid_combo.set('')
        re_name_ent.delete(0,END)
        rebid_combo.set('')
        re_bname_ent.delete(0,END)
        re_issuedate_ent.delete(0,'end')
        re_date_ent.delete(0,'end')
        re_fine_ent.delete(0,END)

    def display_librariandata():   
        sql='select * from issuebooks'
        mycursor.execute(sql)
        fetched_data=mycursor.fetchall()
        Lidetails1.delete(*Lidetails1.get_children())
        for data in fetched_data:
            datalist=list(data)
            Lidetails1.insert('',END,values=datalist)
    def display_returndata():     
        sql='select * from returnbooks'
        mycursor.execute(sql)
        fetched_data=mycursor.fetchall()
        Lidetails.delete(*Lidetails.get_children())
        for data in fetched_data:
            datalist=list(data)
            Lidetails.insert('',END,values=datalist)
        move_selected_item()
    
    def displaySelectedItem(a):
        clear_Entries()  # Clear existing entries    
        selected_items = Lidetails1.selection()  # Get the selected items
        # Check if any item is selected
        if not selected_items:
            message_box(message='item selected.')
            return  # Exit if no item is selected

        selecteditem = selected_items[0]  # Get the first selected item

        # Set values in the Entry and ComboBox widgets
        reid_combo.insert(0, Lidetails1.item(selecteditem)['values'][1])  # Assuming this is the name
        re_name_ent.insert(0, Lidetails1.item(selecteditem)['values'][2])  # Assuming this is the name
        rebid_combo.insert(0,Lidetails1.item(selecteditem)['values'][3])        # insert value for sdep_combo
        re_bname_ent.insert(0,Lidetails1.item(selecteditem)['values'][4])   
        re_issuedate_ent.insert(0,Lidetails1.item(selecteditem)['values'][5])  
 
    def calculate_fine():
        date1 = re_issuedate_ent.get_date() #4-10-24
        date2 = re_date_ent.get_date() #31-10-24
        delta = (date2 - date1).days     #27days
        if delta<=5:        
            re_fine_ent.insert(0,"No Fine")
        else:
            fine=delta-5 #27-5=22
            # result=
            re_fine_ent.insert(0,"Rs %d" % (int(fine*50))) #rs 22*50=1100  

    def init_database():    
        sql="insert into returnbooks(Stid,Bookid,BookName,issuDate,returnDate,fine) Values(%s,%s,%s,%s,%s,%s)"
        val=(reid_combo.get(),rebid_combo.get(),re_bname_ent.get(),re_issuedate_ent.get(), re_date_ent.get(),re_fine_ent.get())
        mycursor.execute(sql,val)
        mydb.commit()
        message_box(message='Details Stored Successfully')
        display_returndata()  
    def move_selected_item():
        # Get the selected item from the first Treeview
        selected_items = Lidetails1.selection()
        
        # Check if any item is selected
        if not selected_items:
            print("No item selected")  # Or use a message box
            return
        
        # Retrieve the first selected item
        selected_item = selected_items[0]
        
        # Retrieve the item details
        item_data = Lidetails1.item(selected_item, 'values')
        
        # Delete the item from the first Treeview
        Lidetails1.delete(selected_item)
        
        # Insert the item into the second Treeview
        Lidetails.insert('', 'end', values=item_data)

    def logout():
        confirm=confirmation_box(message='Do You want to \n Logout Your Account?')
        if confirm:
            returnbook_page.destroy()
            login_page()
            

    reid_lb=tk.Label(returnbook_page,text="StudentId:",font=('Bold',18),fg=bg_color)
    reid_lb.place(x=200,y=60)
    reid_combo=Combobox(returnbook_page,font=('Bold',15),justify=tk.CENTER)
    reid_combo.place(x=600,y=60)
    re_name_lb=tk.Label(returnbook_page,text="Name:",font=('Bold',18),fg=bg_color)
    re_name_lb.place(x=200,y=110)

    re_name_ent=Entry(returnbook_page,font=('Bold',15),fg=bg_color)
    re_name_ent.place(x=600,y=110)

    rebid_lbl=tk.Label(returnbook_page,text="BookId:",font=('Bold',18),fg=bg_color)
    rebid_lbl.place(x=200,y=160)

    rebid_combo=Combobox(returnbook_page,font=('Bold',15))
    rebid_combo.place(x=600,y=160)


    re_bname_lb=tk.Label(returnbook_page,text="BookName:",font=('Bold',18),fg=bg_color)
    re_bname_lb.place(x=200,y=210)

    re_bname_ent=tk.Entry(returnbook_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    re_bname_ent.place(x=600,y=210)
    re_issuedate_lbl=tk.Label(returnbook_page,text="Issue Date:",font=('Bold',18),fg=bg_color)
    re_issuedate_lbl.place(x=200,y=260)
    re_issuedate_ent=DateEntry(returnbook_page,selectmode='day',date_pattern='d/m/yy',font=('Bold',15),justify=tk.CENTER)
    re_issuedate_ent.place(x=600,y=260)
    re_date_lbl=tk.Label(returnbook_page,text="Return Date:",font=('Bold',18),fg=bg_color)
    re_date_lbl.place(x=200,y=310)
    re_date_ent=DateEntry(returnbook_page,selectmode='day',date_pattern='d/m/yy',font=('Bold',15),justify=tk.CENTER)
    re_date_ent.place(x=600,y=310)

    re_fine_lbl=tk.Label(returnbook_page,text="Fine:",font=('Bold',18),fg=bg_color)
    re_fine_lbl.place(x=200,y=360)
    re_fine_ent=tk.Entry(returnbook_page,font=('Bold',15),fg=bg_color,justify=tk.CENTER)
    re_fine_ent.place(x=600,y=360)
    cal_btn=tk.Button(returnbook_page,bg=bg_color,text="Calculate",fg='white',font=('Bold',15),bd=0,command=calculate_fine)
    cal_btn.place(x=850,y=360,width=100)
    re_btn=tk.Button(returnbook_page,bg=bg_color,text="Return",fg='white',font=('Bold',15),bd=0,command=init_database)
    re_btn.place(x=250,y=410,width=100)
    reset_btn=tk.Button(returnbook_page,bg=bg_color,text="Reset",fg='white',font=('Bold',15),bd=0,command=clear_Entries)
    reset_btn.place(x=450,y=410,width=100)
    delete_btn=tk.Button(returnbook_page,bg=bg_color,text="Logout",fg='white',font=('Bold',15),bd=0,command=logout)
    delete_btn.place(x=650,y=410,width=100)

    return_list=tk.Label(returnbook_page,text="Book Issued",font=('Bold',18),fg='red')
    return_list.place(x=200,y=450)
    Lidetails1=Treeview(returnbook_page,columns=('Idnum','Stid','StName','Bookid','BookName','issueDate'))
    Lidetails1.heading('Idnum',text='Idnum')
    Lidetails1.heading('Stid',text='Stid')
    Lidetails1.heading('StName',text='StName')
    Lidetails1.heading('Bookid',text='Bookid')
    Lidetails1.heading('BookName',text='BookName')
    Lidetails1.heading('issueDate',text='issueDate')
    Lidetails1.column('Idnum',width=50,anchor=tk.W)
    Lidetails1.column('Stid',width=50,anchor=tk.W)
    Lidetails1.column('StName',width=100,anchor=tk.W)
    Lidetails1.column('Bookid',width=100,anchor=tk.W)
    Lidetails1.column('BookName',width=100,anchor=tk.W)
    Lidetails1.column('issueDate',width=100,anchor=tk.W)
    Lidetails1.config(show='headings')
    Lidetails1.place(x=10,y=480,width=500,height=120)
    scrollBarx=Scrollbar(Lidetails1,orient=HORIZONTAL)
    scrollBary=Scrollbar(Lidetails1,orient=VERTICAL)
    scrollBarx.pack(side=BOTTOM,fill=X)
    scrollBary.pack(side=RIGHT,fill=Y)
    xscrollcommand=scrollBarx.set
    yscrollcommand=scrollBary.set
    Lidetails1.bind("<<TreeviewSelect>>",displaySelectedItem)
    student_list=tk.Label(returnbook_page,text="Book Returned",font=('Bold',18),fg='red')
    student_list.place(x=750,y=450)
    Lidetails=Treeview(returnbook_page,columns=('RNum','Stid','Bookid','BookName','issueDate','ReturnDate','Fine'))
    Lidetails.heading('RNum',text='RNum')
    Lidetails.heading('Stid',text='Stid')
    Lidetails.heading('Bookid',text='Bookid')
    Lidetails.heading('BookName',text='BookName')
    Lidetails.heading('issueDate',text='issueDate')
    Lidetails.heading('ReturnDate',text='ReturnDate')
    Lidetails.heading('Fine',text='Fine')
    Lidetails.column('RNum',width=50,anchor=tk.W)
    Lidetails.column('Stid',width=50,anchor=tk.W)
    Lidetails.column('Bookid',width=50,anchor=tk.W)
    Lidetails.column('BookName',width=100,anchor=tk.W)
    Lidetails.column('issueDate',width=70,anchor=tk.W)
    Lidetails.column('ReturnDate',width=70,anchor=tk.W)
    Lidetails.column('Fine',width=50,anchor=tk.W)
    Lidetails.config(show='headings')
    Lidetails.place(x=550,y=480,width=600,height=120)
    scrollBarx=Scrollbar(Lidetails,orient=HORIZONTAL)
    scrollBary=Scrollbar(Lidetails,orient=VERTICAL)
    scrollBarx.pack(side=BOTTOM,fill=X)
    scrollBary.pack(side=RIGHT,fill=Y)
    xscrollcommand=scrollBarx.set
    # yscrollcommand=scrollBary.set
    # student_class_btn=Combobox(add_account_pg,font=('Bold',15),state='readonly',value=class_list)
    # student_class_btn.place(x=5,y=470,width=180,height=30)
    # student_class_btn.bind('<KeyRelease>',lambda e:remove_highlight_warning(entry=student_class_btn))
    display_librariandata()
    display_returndata()
# returnbook_page()

top.mainloop()