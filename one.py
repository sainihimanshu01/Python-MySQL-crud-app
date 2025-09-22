import mysql.connector as connector

class Database:
    def __init__(self):
        self.con=connector.connect(host='localhost',
                                   user='root',
                                   password='root123',
                                   database='one') #optional 
        query= 'create table if not exists user(userID int primary key, userName varchar(200),phone varchar(12))'
        cur=self.con.cursor()
        cur.execute(query)
        print("Created")

    #Insert
    def insert_in_table(self,userid,username,phone):
        query = "insert into user(userId,userName,phone) values({},'{}','{}')".format(userid,username,phone)
        cur=self.con.cursor()
        cur.execute(query)
        self.con.commit()
        print("user saved to database")
    #Fetch All
    def fetch_all(self):
        query= "select * from user"
        cur=self.con.cursor()
        cur.execute(query)
        for row in cur:
            print("User Id : ",row[0])
            print("user name ;",row[1])
            print("User Phone :",row[2])
            print()
            print()
    def delete_from_user(self,userId):
        query="delete from user where userID= {}".format(userId)
        print(query)
        c= self.con.cursor()
        c.execute(query)
        self.con.commit()
        print("deleted")

    #update
    def update_table(self,userId,newName,newPhone):
        query="update user set userName='{}',phone='{}' where userId={}".format(
            newName,newPhone,userId)
        print(query)
        cur = self.con.cursor()
        cur.execute(query)
        self.con.commit()
        print("updated")
   
