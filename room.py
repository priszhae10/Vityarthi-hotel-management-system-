from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk
import random
import mysql.connector
from tkinter import messagebox
from time import strftime
from datetime import datetime

class roombooking:
    def __init__(self,root):
        self.root=root
        self.root.title("hotel management system")
        self.root.geometry("1690x620+238+395")
#**********************Variable*******************
        self.var_contact=StringVar()
        self.var_checkin=StringVar()
        self.var_checkout=StringVar()
        self.var_roomtype=StringVar()
        self.var_roomavailable=StringVar()
        self.var_meal=StringVar()
        self.var_noofdays=StringVar()
        self.var_paidtax=StringVar()
        self.var_actualtotal=StringVar()
        self.var_total=StringVar()
#***********************Title*********************
        lbl_title=Label(self.root,text="ROOM BOOKING DETAILS",font=("times new roman",22,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1690,height=50)
#***********************Logo**********************
        img2=Image.open(r"C:\Users\admin\Desktop\hotel images\room.png")
        img2=img2.resize((130,60),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        lblimg=Label(self.root,image=self.photoimg2,bd=4,relief=RIDGE)
        lblimg.place(x=0,y=0,width=130,height=50)
#*********************Labelframe******************
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text='Room Booking Details',font=("times new roman",19,"bold"),padx=2)
        labelframeleft.place(x=5,y=49,width=599,height=690)
#******************Labels and entry***************
        #Customer contact-------------------------
        lbl_cust_contact=Label(labelframeleft,text='Customer Contact',font=("times new roman",19,"bold"),padx=2,pady=6)
        lbl_cust_contact.grid(row=0,column=0,sticky=W)
        entry_contact=ttk.Entry(labelframeleft,width=17,textvariable=self.var_contact,font=("times new roman",20,"bold"))
        entry_contact.grid(row=0,column=1,sticky=W)
        
        #Fetch data button------------------------
        btnfetchdata=Button(labelframeleft,text='FETCH DATA',command=self.fetch_contact,font=("times new roman",15,"bold"),bg='black',fg='gold',width=11)
        btnfetchdata.place(x=450,y=3)
        
        #Check_in Date----------------------------
        check_in_date=Label(labelframeleft,text='Check_in Date:',font=("times new roman",19,"bold"),padx=2,pady=6)
        check_in_date.grid(row=1,column=0,sticky=W)
        txtcheck_in_date=ttk.Entry(labelframeleft,width=25,textvariable=self.var_checkin,font=("times new roman",20,"bold"))
        txtcheck_in_date.grid(row=1,column=1)

        #Check_out Date---------------------------
        lbl_Check_out=Label(labelframeleft,text='Check_out Date:',font=("times new roman",19,"bold"),padx=2,pady=6)
        lbl_Check_out.grid(row=2,column=0,sticky=W)
        txt_Check_out=ttk.Entry(labelframeleft,width=25,textvariable=self.var_checkout,font=("times new roman",20,"bold"))
        txt_Check_out.grid(row=2,column=1)

        #Room Type--------------------------------
        label_roomtype=Label(labelframeleft,text='Room Type:',font=("times new roman",19,"bold"),padx=2,pady=6)
        label_roomtype.grid(row=3,column=0,sticky=W)

        conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select RoomType from details")
        ide=my_cursor.fetchall()
        
        combo_roomtype=ttk.Combobox(labelframeleft,width=24,textvariable=self.var_roomtype,font=("times new roman",20,"bold"),state='readonly')
        combo_roomtype['value']=ide
        combo_roomtype.current(0)
        combo_roomtype.grid(row=3,column=1)
        
        #Available room---------------------------
        lblroomAvailable=Label(labelframeleft,text='Available room:',font=("times new roman",19,"bold"),padx=2,pady=6)
        lblroomAvailable.grid(row=4,column=0,sticky=W)
        #txtroomAvailable=ttk.Entry(labelframeleft,width=25,textvariable=self.var_roomavailable,font=("times new roman",20,"bold"))
        #txtroomAvailable.grid(row=4,column=1)

        conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select RoomNo from details")
        rows=my_cursor.fetchall()
        
        combo_RoomNo=ttk.Combobox(labelframeleft,width=24,textvariable=self.var_roomavailable,font=("times new roman",20,"bold"),state='readonly')
        combo_RoomNo['value']=rows
        combo_RoomNo.current(0)
        combo_RoomNo.grid(row=4,column=1)

        #Meal-------------------------------------
        lblmeal=Label(labelframeleft,text='Meal:',font=("times new roman",19,"bold"),padx=2,pady=6)
        lblmeal.grid(row=5,column=0,sticky=W)
        txtmeal=ttk.Entry(labelframeleft,width=25,textvariable=self.var_meal,font=("times new roman",20,"bold"))
        txtmeal.grid(row=5,column=1)

        #No of days-------------------------------
        lblNoOfdays=Label(labelframeleft,text='No of days:',font=("times new roman",19,"bold"),padx=2,pady=6)
        lblNoOfdays.grid(row=6,column=0,sticky=W)
        txtNoOfdays=ttk.Entry(labelframeleft,width=25,textvariable=self.var_noofdays,font=("times new roman",20,"bold"))
        txtNoOfdays.grid(row=6,column=1)

        #Paid tax---------------------------------
        lblNoOfdays=Label(labelframeleft,text='Paid tax:',font=("times new roman",19,"bold"),padx=2,pady=6)
        lblNoOfdays.grid(row=7,column=0,sticky=W)
        txtNoOfdays=ttk.Entry(labelframeleft,width=25,textvariable=self.var_paidtax,font=("times new roman",20,"bold"))
        txtNoOfdays.grid(row=7,column=1)

        #Sub Total--------------------------------
        lblNoOfdays=Label(labelframeleft,text='Sub Total:',font=("times new roman",19,"bold"),padx=2,pady=6)
        lblNoOfdays.grid(row=8,column=0,sticky=W)
        txtNoOfdays=ttk.Entry(labelframeleft,width=25,textvariable=self.var_actualtotal,font=("times new roman",20,"bold"))
        txtNoOfdays.grid(row=8,column=1)

        #Total cost-------------------------------
        lblIdnumber=Label(labelframeleft,text='Total Cost:',font=("times new roman",19,"bold"),padx=2,pady=6)
        lblIdnumber.grid(row=9,column=0,sticky=W)
        txtIdnumber=ttk.Entry(labelframeleft,width=25,textvariable=self.var_total,font=("times new roman",20,"bold"))
        txtIdnumber.grid(row=9,column=1)

#**********************Bill button****************
        btnbill=Button(labelframeleft,text='BILL',command=self.total,font=("times new roman",16,"bold"),bg='black',fg='gold',width=11)
        btnbill.grid(row=10,column=0,padx=1,sticky=W)
#*************************Btns********************
        btn_frame=Frame(labelframeleft,bd=1,relief=RIDGE)
        btn_frame.place(x=0,y=494,width=650,height=60)
        
        btnAdd=Button(btn_frame,text='ADD',command=self.add_data,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btnAdd.grid(row=0,column=0,padx=1)

        btnupdate=Button(btn_frame,text='UPDATE',command=self.update,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btnupdate.grid(row=0,column=1,padx=1)

        btndelete=Button(btn_frame,text='DELETE',command=self.mdelete,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btndelete.grid(row=0,column=2,padx=1)

        btnreset=Button(btn_frame,text='RESET',command=self.reset,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btnreset.grid(row=0,column=3,padx=1)
#*********************Right side image************
        img6=Image.open(r"C:\Users\admin\Desktop\hotel images\room2.jpg")
        img6=img6.resize((710,300),Image.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)
        lblimg=Label(self.root,image=self.photoimg6,bd=4,relief=RIDGE)
        lblimg.place(x=975,y=50,width=715,height=310)
#*****************Table frame search system*******
        table_frame=LabelFrame(self.root,bd=2,relief=RIDGE,text='View Details and Search System',font=("times new roman",22,"bold"),padx=2)
        table_frame.place(x=603,y=330,width=1110,height=499)
        
        lblsearchby=Label(table_frame,text='Search By:',font=("times new roman",22,"bold"),bg="red",fg="white",width=9)
        lblsearchby.grid(row=0,column=0,sticky=W,padx=1)
        
        self.search1_var=StringVar()
        combo_search=ttk.Combobox(table_frame,width=22,textvariable=self.search1_var,font=("times new roman",21,"bold"),state='readonly')
        combo_search['value']=('Contact','Room')
        combo_search.current(0)
        combo_search.grid(row=0,column=1,padx=1)

        self.txt1_search=StringVar()
        txtsearch=ttk.Entry(table_frame,width=21,textvariable=self.txt1_search,font=("times new roman",21,"bold"))
        txtsearch.grid(row=0,column=2,padx=1)

        btnsearch=Button(table_frame,text='Search',command=self.search,font=("times new roman",14,"bold"),bg='black',fg='gold',width=12)
        btnsearch.grid(row=0,column=3,padx=1)

        btnshowall=Button(table_frame,text='Show All',command=self.fetch_data,font=("times new roman",14,"bold"),bg='black',fg='gold',width=12)
        btnshowall.grid(row=0,column=4,padx=1)
#*********************Show data table*************
        details_table=Frame(table_frame,bd=1,relief=RIDGE)
        details_table.place(x=0,y=38,width=1082,height=220)

        scroll_x=ttk.Scrollbar(details_table,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(details_table,orient=VERTICAL)

        self.room_table=ttk.Treeview(details_table,column=('Contact','Checkin','Checkout','Roomtype','Roomavailable','Meal','No of days',),
                                                                     xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading('Contact',text="Contact")
        self.room_table.heading('Checkin',text="Checkin")
        self.room_table.heading('Checkout',text="Checkout")
        self.room_table.heading('Roomtype',text="Roomtype")
        self.room_table.heading('Roomavailable',text="Room No")
        self.room_table.heading('Meal',text="Meal")
        self.room_table.heading('No of days',text="No of days")

        self.room_table["show"]='headings'
        
        self.room_table.column("Contact",width=110)
        self.room_table.column("Checkin",width=110)
        self.room_table.column("Checkout",width=110)
        self.room_table.column("Roomtype",width=110)
        self.room_table.column("Roomavailable",width=110)
        self.room_table.column("Meal",width=110)
        self.room_table.column("No of days",width=110)
        self.room_table.pack(fill=BOTH,expand=1)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
#********************Add function*****************
    def add_data(self):
        if self.var_contact.get()=="" or self.var_checkin.get()=="":
            messagebox.showerror("ERROR","All Fields are Required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into room1 values(%s,%s,%s,%s,%s,%s,%s)",(
                                                                    self.var_contact.get(),
                                                                    self.var_checkin.get(),
                                                                    self.var_checkout.get(),
                                                                    self.var_roomtype.get(),
                                                                    self.var_roomavailable.get(),
                                                                    self.var_meal.get(),
                                                                    self.var_noofdays.get()
                                                                               ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Room Booked",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)
#*********************Fetch data******************
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from room1")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()
        conn.close()
#**********************Getcursor******************
    def get_cursor(self,events=""):
        cursor_row=self.room_table.focus()
        content=self.room_table.item(cursor_row)
        row=content["values"]

        self.var_contact.set(row[0])
        self.var_checkin.set(row[1])
        self.var_checkout.set(row[2])
        self.var_roomtype.set(row[3])
        self.var_roomavailable.set(row[4])
        self.var_meal.set(row[5])
        self.var_noofdays.set(row[6])
#*******************Update function***************
    def update(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","Please enter mobile number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
            my_cursor=conn.cursor()
            my_cursor.execute("update room1 set check_in=%s,check_out=%s,roomtype=%s,roomavailable=%s,meal=%s,noOfdays=%s where Contact=%s",(
                                                                                                                self.var_checkin.get(),
                                                                                                                self.var_checkout.get(),
                                                                                                                self.var_roomtype.get(),
                                                                                                                self.var_roomavailable.get(),
                                                                                                                self.var_meal.get(),
                                                                                                                self.var_noofdays.get(),
                                                                                                                self.var_contact.get()
                                                                                                                                    ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update","Room details has been updated successfully",parent=self.root)
#*******************delete function***************
    def mdelete(self):
        mdelete=messagebox.askyesno("HOTEL MANAGEMENT SYSTEM","Do you want delete this customer",parent=self.root)
        if mdelete>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
            my_cursor=conn.cursor()
            query="delete from room1 where Contact=%s"
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
        else:
            if not mdelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()
#*******************reset function****************
    def reset(self):
        self.var_contact.set("")
        self.var_checkin.set("")
        self.var_checkout.set("")
        self.var_roomtype.set("")
        self.var_roomavailable.set("")
        self.var_meal.set("")
        self.var_noofdays.set("")
        self.var_paidtax.set("")
        self.var_actualtotal.set("")
        self.var_total.set("")
#******************All data fetch*****************
    def fetch_contact(self):
        if self.var_contact.get()=="":
            messagebox.showerror("ERROR","Please enter contact number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
            my_cursor=conn.cursor()
            query=("select Name from customer where Mobile=%s")
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()

            if row==None:
                messagebox.showerror("Error","This number not found",parent=self.root)
            else:
                conn.commit()
                conn.close()

                showdataframe=Frame(self.root,bd=4,relief=RIDGE,padx=2)
                showdataframe.place(x=605,y=52,width=370,height=280)

                lblName=Label(showdataframe,text="Name:",font=("arial",18,"bold"))
                lblName.place(x=0,y=0)

                lbl=Label(showdataframe,text=row,font=("arial",18,"bold"))
                lbl.place(x=75,y=0)
#*********************Gender**********************
                conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
                my_cursor=conn.cursor()
                query=("select Gender from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblGender=Label(showdataframe,text="Gender:",font=("arial",18,"bold"))
                lblGender.place(x=0,y=55)

                lbl2=Label(showdataframe,text=row,font=("arial",18,"bold"))
                lbl2.place(x=95,y=55)
#*********************Mother**********************
                conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
                my_cursor=conn.cursor()
                query=("select Mother from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblGender=Label(showdataframe,text="Mother Name:",font=("arial",18,"bold"))
                lblGender.place(x=0,y=110)

                lbl2=Label(showdataframe,text=row,font=("arial",18,"bold"))
                lbl2.place(x=160,y=110)
#******************Nationality********************
                conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
                my_cursor=conn.cursor()
                query=("select Nationality from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lblnationality=Label(showdataframe,text="Nationality:",font=("arial",18,"bold"))
                lblnationality.place(x=0,y=165)

                lbl3=Label(showdataframe,text=row,font=("arial",18,"bold"))
                lbl3.place(x=135,y=165)
#*******************Address***********************
                conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
                my_cursor=conn.cursor()
                query=("select Address from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()

                lbladdress=Label(showdataframe,text="Address:",font=("arial",18,"bold"))
                lbladdress.place(x=0,y=220)

                lbl4=Label(showdataframe,text="\n".join(row),font=("arial",18,"bold"))
                lbl4.place(x=105,y=220)
#****************Search system********************
    def search(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="yash5",database="management")
        my_cursor=conn.cursor()

        my_cursor.execute("select * from room1 where "+str(self.search1_var.get())+" LIKE '%"+str(self.txt1_search.get())+"%'")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()
        conn.close()
#********************Total************************
    def total(self):
        inDate=self.var_checkin.get()
        outDate=self.var_checkout.get()
        inDate=datetime.strptime(inDate,"%d/%m/%Y")
        outDate=datetime.strptime(outDate,"%d/%m/%Y")
        self.var_noofdays.set(abs(outDate-inDate).days)
        if (self.var_meal.get()=="Breakfast" and self.var_roomtype.get()=="Deluxe"):
            q1=float(1000)
            q2=float(1050)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Lunch" and self.var_roomtype.get()=="Deluxe"):
            q1=float(1200)
            q2=float(1100)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Dinner" and self.var_roomtype.get()=="Deluxe"):
            q1=float(1300)
            q2=float(1400)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Breakfast" and self.var_roomtype.get()=="Single"):
            q1=float(250)
            q2=float(100)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Lunch" and self.var_roomtype.get()=="Single"):
            q1=float(350)
            q2=float(300)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Dinner" and self.var_roomtype.get()=="Single"):
            q1=float(450)
            q2=float(400)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Breakfast" and self.var_roomtype.get()=="Double"):
            q1=float(350)
            q2=float(200)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Lunch" and self.var_roomtype.get()=="Double"):
            q1=float(450)
            q2=float(350)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Dinner" and self.var_roomtype.get()=="Double"):
            q1=float(600)
            q2=float(500)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)

        elif (self.var_meal.get()=="Breakfast" and self.var_roomtype.get()=="Luxury"):
            q1=float(1200)
            q2=float(1200)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)

        elif (self.var_meal.get()=="Lunch" and self.var_roomtype.get()=="Luxury"):
            q1=float(1350)
            q2=float(1400)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)

        elif (self.var_meal.get()=="Dinner" and self.var_roomtype.get()=="Luxury"):
            q1=float(1600)
            q2=float(1500)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3*q4)
            Tax="Rs."+str("%.2f"%((q5)*0.3))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.3)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)

if __name__== "__main__":
    root=Tk()
    obj=roombooking(root)
    root.mainloop()
