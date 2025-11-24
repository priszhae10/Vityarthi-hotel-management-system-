from tkinter import *
from PIL import Image,ImageTk
from customer import cust_win
from room import roombooking
from details import detailsroom
class hotelmanagementsystem:
    def __init__(self,root):
        self.root=root
        self.root.title("hotel management system")
        self.root.geometry("1920x1009+0+0")
# *******************1st image********************
        img1=Image.open(r"C:\Users\admin\Desktop\hotel images\image1.jpg")
        img1=img1.resize((1890,300),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        lblimg=Label(self.root,image=self.photoimg1,bd=4,relief=RIDGE)
        lblimg.place(x=0,y=0,width=1950,height=300)
# *********************Logo***********************
        img2=Image.open(r"C:\Users\admin\Desktop\hotel images\logo1.png")
        img2=img2.resize((330,300),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        lblimg=Label(self.root,image=self.photoimg2,bd=4,relief=RIDGE)
        lblimg.place(x=0,y=0,width=330,height=300)
# *********************Title**********************
        lbl_title=Label(self.root,text="HOTEL MANAGEMENT SYSTEM",font=("times new roman",40,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=296,width=1930,height=60)
# *********************Frame**********************
        main_frame=Frame(self.root,bd=4,relief=RIDGE)
        main_frame.place(x=0,y=356,width=1990,height=790)
# *********************Menu***********************
        lbl_menu=Label(main_frame,text=" MENU",font=("times new roman",20,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_menu.place(x=0,y=0,width=230)
# ******************Button frame******************
        btn_frame=Frame(main_frame,bd=4,relief=RIDGE)
        btn_frame.place(x=0,y=40,width=228,height=167)
        
        cust_btn=Button(btn_frame,text="CUSTOMER",command=self.cust_details,width=17,font=("times new roman",17,"bold"),bg="black",fg="gold",bd=0,cursor="hand1")
        cust_btn.grid(row=0,column=0,pady=1)

        room_btn=Button(btn_frame,text="ROOM ",command=self.roombooking,width=17,font=("times new roman",17,"bold"),bg="black",fg="gold",bd=0,cursor="hand1")
        room_btn.grid(row=1,column=0,pady=1)

        details_btn=Button(btn_frame,text="DETAILS ",command=self.details_room,width=17,font=("times new roman",17,"bold"),bg="black",fg="gold",bd=0,cursor="hand1")
        details_btn.grid(row=2,column=0,pady=1)

        logout_btn=Button(btn_frame,text="LOGOUT ",command=self.logout,width=17,font=("times new roman",17,"bold"),bg="black",fg="gold",bd=0,cursor="hand1")
        logout_btn.grid(row=3,column=0,pady=1)
# ****************RIGHT SIDE IMAGE****************
        img3=Image.open(r"C:\Users\admin\Desktop\hotel images\hotel1.jpg")
        img3=img3.resize((1699,650),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        lblimg1=Label(main_frame,image=self.photoimg3,bd=4,relief=RIDGE)
        lblimg1.place(x=230,y=0,width=1689,height=660)
# ******************Down images*******************
        img4=Image.open(r"C:\Users\admin\Desktop\hotel images\food2.jpg")
        img4=img4.resize((230,251),Image.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        lblimg1=Label(main_frame,image=self.photoimg4,bd=4,relief=RIDGE)
        lblimg1.place(x=0,y=208,width=230,height=254)

        img5=Image.open(r"C:\Users\admin\Desktop\hotel images\food.jpg")
        img5=img5.resize((230,195),Image.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)
        lblimg1=Label(main_frame,image=self.photoimg5,bd=4,relief=RIDGE)
        lblimg1.place(x=0,y=449,width=230,height=199)

    def cust_details(self):
        self.new_window=t=Toplevel(self.root)
        self.app=cust_win(self.new_window)

    def roombooking(self):
        self.new_window=t=Toplevel(self.root)
        self.app=roombooking(self.new_window)
        
    def details_room(self):
        self.new_window=t=Toplevel(self.root)
        self.app=detailsroom(self.new_window)

    def logout(self):
        self.root.destroy()
              
if __name__== "__main__":
    root=Tk()
    obj=hotelmanagementsystem(root)
    root.mainloop()
