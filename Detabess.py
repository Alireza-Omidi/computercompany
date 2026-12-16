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
