from tkinter import *
from tkinter import messagebox
import Detabess
win=Tk()
win.geometry('650x400')
db1=Detabess.Databes('f:/alireza.db')
win.resizable(0,0)
win.config(bg='light blue')

 #=========def=========================================

def insert():
    productcode=ent_productcode.get()
    productname=ent_productname.get()
    companyname=ent_companyname.get()
    price=ent_price.get()
    db1.insert_record(productcode,productname,companyname,price)
    show()
    clear()
    ent_companyname.delete(0,END)   
    ent_price.delete(0,END)
    ent_productcode.delete(0,END)
    ent_productname.delete(0,END)

def clear():
    ent_productcode.delete(0,END)
    ent_productname.delete(0,END)
    ent_companyname.delete(0,END)
    ent_price.delete(0,END)

def show():
    lst_computer.delete(0,END)
    records=db1.select_record()
    for rec in records:
        lst_computer.insert(END,rec)
    clear()
def delete():
    selected=lst_computer.curselection()
    if selected:
        rec=lst_computer.get(selected[0])
        ans=messagebox.askyesno("Delete","Do you want to delete this person?")
        if ans:
            db1.delete_record(rec[0])
            show()
        ent_companyname.delete(0,END)   
        ent_price.delete(0,END)
        ent_productcode.delete(0,END)
        ent_productname.delete(0,END)


def search():
    productcode=ent_productcode.get()
    lst_computer.delete(0,END)
    records=db1.select_record()
    for rec in records:
        if productcode==str(rec[1]):    
            lst_computer.insert(END,rec)
    clear()

def select(event):
    selected=lst_computer.curselection()
    if selected:
        rec=lst_computer.get(selected[0])
        ent_productcode.delete(0,END)
        ent_productname.delete(0,END)
        ent_companyname.delete(0,END)
        ent_price.delete(0,END)
        ent_productcode.insert(0,rec[1])
        ent_productname.insert(0,rec[2])
        ent_companyname.insert(0,rec[3])
        ent_price.insert(0,rec[4])

#=================label===============================

lbl_productcode=Label(win,text='کد کالا',font='arial 15 bold',bg='light blue')
lbl_productcode.place(x=10,y=12)

lbl_productname=Label(win,text='نام کالا',font='arial 15 bold',bg='light blue')
lbl_productname.place(x=350,y=12)

lbl_companyname=Label(win,text='نام شرکت',font='arial 15 bold',bg='light blue')
lbl_companyname.place(x=5,y=80)

lbl_price=Label(win,text='قیمت',font='arial 15 bold',bg='light blue')
lbl_price.place(x=350,y=80)

#================Entry========================

ent_productcode=Entry(win,font='arial 15 bold')
ent_productcode.place(x=70,y=12)

ent_productname=Entry(win,font='arial 15 bold')
ent_productname.place(x=420,y=12)

ent_companyname=Entry(win,font='arial 15 bold')
ent_companyname.place(x=80,y=80)

ent_price=Entry(win,font='arial 15 bold')
ent_price.place(x=420,y=80)

#==================Butten====================

btn_insert=Button(win,text='اضافه کردن',font='arial 12 bold',command=insert)
btn_insert.place(x=450,y=200)

btn_show=Button(win,text='مشاهده همه',font='arial 12 bold',command=show)
btn_show.place(x=450,y=150)

btn_delete=Button(win,text='حذف کردن',font='arial 12 bold',command=delete)
btn_delete.place(x=450,y=300)

btn_search=Button(win,text='    جستجو  ',font='arial 12 bold',command=search)
btn_search.place(x=450,y=250)

btn_exit=Button(win,text='   بستن    ',font='arial 12 bold',command=win.destroy)
btn_exit.place(x=450,y=350)

#============listbox============

scroll=Scrollbar(win)
scroll.place(x=300,y=150,width=20,height=200)

lst_computer=Listbox(win,width=50,height=15,yscrollcommand=scroll.set)
lst_computer.place(x=10,y=150,width=290,height=200)

scroll.config(command=lst_computer.yview)
lst_computer.bind("<<ListboxSelect>>",select)

show()

win.mainloop()
import sqlite3
class Databes():
    def __init__(self,db):
        self.con=sqlite3.connect(db)
        self.cur=self.con.cursor()
        self.cur.execute('''CREATE TABLE IF NOT EXISTS computer (id INTEGER PRIMARY KEY, product_code TEXT, product_name TEXT, company_name TEXT, price INTEGER)''')
        self.con.commit()
    def insert_record(self,productcode,productname,companyname,price):
        query_insert='insert into computer (product_code,product_name,company_name,price) values(?,?,?,?)'
        self.cur.execute(query_insert,(productcode,productname,companyname,price))
        self.con.commit()
    def select_record(self):
        self.cur.execute('select * from computer')
        return self.cur.fetchall()
    def delete_record(self,id):
         self.cur.execute('delete from computer where id=?',(id,))
         self.con.commit()