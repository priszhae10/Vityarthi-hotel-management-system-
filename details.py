from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk
import random
import mysql.connector
from tkinter import messagebox
from time import strftime
from datetime import datetime

class detailsroom:
    def __init__(self,root):
        self.root=root
        self.root.title("hotel management system")
        self.root.geometry("1690x620+238+395")
# *********************Title**********************
        lbl_title=Label(self.root,text="ROOM BOOKING DETAILS",font=("times new roman",22,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1690,height=50)
# *********************Logo***********************
        img2=Image.open(r"C:\Users\admin\Desktop\hotel images\hotel.jpg")
        img2=img2.resize((130,60),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        lblimg=Label(self.root,image=self.photoimg2,bd=4,relief=RIDGE)
        lblimg.place(x=0,y=0,width=130,height=50)
#*******************Labelframe********************
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text='New Room Add',font=("times new roman",19,"bold"),padx=2)
        labelframeleft.place(x=5,y=49,width=699,height=490)

        #Floor------------------------------------
        lbl_floor=Label(labelframeleft,text='Floor',font=("times new roman",19,"bold"),padx=2,pady=6)
        lbl_floor.grid(row=0,column=0,sticky=W)
        self.var_floor=StringVar()
        entry_floor=ttk.Entry(labelframeleft,width=17,textvariable=self.var_floor,font=("times new roman",20,"bold"))
        entry_floor.grid(row=0,column=1,sticky=W)

        #Room No----------------------------------
        lbl_RoomNo=Label(labelframeleft,text='Room No',font=("times new roman",19,"bold"),padx=2,pady=6)
        lbl_RoomNo.grid(row=1,column=0,sticky=W)
        self.var_roomNo=StringVar()
        entry_RoomNo=ttk.Entry(labelframeleft,width=17,textvariable=self.var_roomNo,font=("times new roman",20,"bold"))
        entry_RoomNo.grid(row=1,column=1,sticky=W)

        #Room type--------------------------------
        lbl_RoomType=Label(labelframeleft,text='Room Type',font=("times new roman",19,"bold"),padx=2,pady=6)
        lbl_RoomType.grid(row=2,column=0,sticky=W)
        self.var_RoomType=StringVar()
        entry_RoomType=ttk.Entry(labelframeleft,width=17,textvariable=self.var_RoomType,font=("times new roman",20,"bold"))
        entry_RoomType.grid(row=2,column=1,sticky=W)
#**********************Btns***********************
        btn_frame=Frame(labelframeleft,bd=1,relief=RIDGE)
        btn_frame.place(x=0,y=294,width=600,height=50)
        
        btnAdd=Button(btn_frame,text='ADD',command=self.add_data,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btnAdd.grid(row=0,column=0,padx=1)

        btnupdate=Button(btn_frame,text='UPDATE',command=self.update,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btnupdate.grid(row=0,column=1,padx=1)

        btndelete=Button(btn_frame,text='DELETE',command=self.mdelete,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btndelete.grid(row=0,column=2,padx=1)

        btnreset=Button(btn_frame,text='RESET',command=self.reset_data,font=("times new roman",17,"bold"),bg='black',fg='gold',width=10)
        btnreset.grid(row=0,column=3,padx=1)
#*****************Table frame search system*******
        table_frame=LabelFrame(self.root,bd=2,relief=RIDGE,text='Show Room Details',font=("times new roman",22,"bold"),padx=2)
        table_frame.place(x=733,y=49,width=900,height=490)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        self.room_table=ttk.Treeview(table_frame,column=('Floor','Roomno','RoomType',),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading('Floor',text="Floor")
        self.room_table.heading('Roomno',text="Roomno")
        self.room_table.heading('RoomType',text="RoomType")

        self.room_table["show"]='headings'
        
        self.room_table.column("Floor",width=200)
        self.room_table.column("Roomno",width=200)
        self.room_table.column("RoomType",width=200)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.room_table.pack(fill=BOTH,expand=1)
        self.fetch_data()
#********************Add function*****************
    def add_data(self):
        if self.var_floor.get()=="" or self.var_RoomType.get()=="":
            messagebox.showerror("ERROR","All Fields are Required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="host",password="morni",database="student1")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into details values(%s,%s,%s)",(
                                                                          self.var_floor.get(),
                                                                          self.var_roomNo.get(),
                                                                          self.var_RoomType.get()
                                                                                               ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","New Room Added Successfully",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)
#********************Fetch data*******************
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="host",password="morni",database="student1")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from details")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()
        conn.close()
#********************Getcursor********************
    def get_cursor(self,events=""):
        cursor_row=self.room_table.focus()
        content=self.room_table.item(cursor_row)
        row=content["values"]

        self.var_floor.set(row[0])
        self.var_roomNo.set(row[1])
        self.var_RoomType.set(row[2])
#*******************Update function***************
    def update(self):
        if self.var_floor.get()=="":
            messagebox.showerror("Error","Please enter floor number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="host",password="morni",database="student1")
            my_cursor=conn.cursor()
            my_cursor.execute("update details set Floor=%s,RoomType=%s where RoomNo=%s",(
                                                                                        self.var_floor.get(),
                                                                                        self.var_RoomType.get(),
                                                                                        self.var_roomNo.get()
                                                                                                            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update","New Room details has been updated successfully",parent=self.root)
#********************Delete function**************
    def mdelete(self):
        mdelete=messagebox.askyesno("HOTEL MANAGEMENT SYSTEM","Do you want delete this Room Details",parent=self.root)
        if mdelete>0:
            conn=mysql.connector.connect(host="localhost",username="host",password="morni",database="student1")
            my_cursor=conn.cursor()
            query="delete from details where RoomNo=%s"
            value=(self.var_roomNo.get(),)
            my_cursor.execute(query,value)
        else:
            if not mdelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()
#************************Reset********************
    def reset_data(self):
        self.var_floor.set("")
        self.var_roomNo.set("")
        self.var_RoomType.set("")

if __name__== "__main__":
    root=Tk()
    obj=detailsroom(root)
    root.mainloop()
    
