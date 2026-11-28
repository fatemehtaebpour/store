import sqlite3
mydb = sqlite3.connect("Shop.db")
mycursor = mydb.cursor()
#customer
def create_customer(name , image , phone ):
    sql = 'INSERT INTO Customers (name , image , phone) VALUES(?,?,?)'
    val = (name , image , phone)
    mycursor.execute(sql , val)
    mydb.commit()
    return mycursor.lastrowid

def read_all_customer():
       sql = 'SELECT * FROM Customers'
       mycursor.execute(sql)
       data = mycursor.fetchall()
       return data 
 

#factor
def create_factor(cid , fdate , ftotal ):
        sql = 'INSERT INTO factor (cid , fdate , ftotal ) VALUES(?,?,?)'
        val = (cid , fdate , ftotal )
        mycursor.execute(sql , val)
        mydb.commit()
        return mycursor.lastrowid

#factor_details
def create_factor_details(fid ,pid ,no , price , total ):
        sql = 'INSERT INTO factor_details (fid ,pid ,no , price , total ) VALUES(?,?,?,?,?)'
        val = (fid ,pid ,no , price , total )
        mycursor.execute(sql , val)
        mydb.commit()
        return mycursor.lastrowid
#product
def create_product(name , Price):
       sql = 'INSERT INTO products (name , Price ) VALUES(?,?)'
       val = (name , Price)
       mycursor.execute(sql,val)
       mydb. commit()
       return mycursor.lastrowid

def create_products(myList):
       sql = 'INSERT INTO factor (name , Price ) VALUES(?,?)'
       val = myList
       mycursor.executemany(sql,val)
       mydb.commit()
       return mycursor.lastrowid

def read_all_products():  
       sql = 'SELECT * FROM Products ORDER BY Price Desc , name DESC'
       mycursor.execute(sql)
       data = mycursor.fetchall()
       return data

def read_products_between(id1,id2):
       sql = 'SELECT * FROM Products WHERE id BETWEEN ? AND ?'
       val = (id1 , id2)
       mycursor.execute(sql , val)
       data = mycursor.fetchall()
       return data

def read_product_by_id(id):
       sql = 'SELECT * FROM Products WHERE id = ?'
       val = (id, )
       mycursor.execute(sql , val)
       data = mycursor.fetchone()
       return data 


def read_product_by_name(name):
       sql = 'SELECT id FROM Products WHERE name=?'
       val = (name,)
       mycursor.execute(sql , val)
       data = mycursor.fetchone()
       if data:
               return data[0]
       return None
       
      


def del_from_product_by_id(id):

     sql = 'DELETE * FROM Products WHERE id = ?'
     val = (id , )
     mycursor.execute(sql , val) 
     mydb.commit()

def update_product(id , price):
       sql = 'UPDATE Products SET price = ? WHERE id = ?'
       val = ( price , id)
       mycursor.execute(sql , val)
       mydb.commit()


print(read_all_products())
       
     