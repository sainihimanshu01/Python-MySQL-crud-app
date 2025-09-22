from one import Database

def main():  #starting of main program
    db=Database()
    while True:
        print("************Welcom***********")
        print()
        print("Press 1  to insert new user")
        print("Press 2  to display all user")
        print("Press 3  to delete user")
        print("Press 4  to update user")
        print("Press 5  to exit program")
        print()
        try:
            choice=int(input())
            if choice==1:
                uid=int(input("enter userID:"))
                username=input("enter userName:")
                phone=input("enter user Phone:")
                db.insert_in_table(uid,username,phone)
            elif choice==2:
                db.fetch_all()
            elif choice==3:
                uid=int(input("enter userId to which want to delete:"))
                db.delete_from_user(uid)
            elif choice==4:
                uid=int(input("enter ID of user :"))
                username=input("new Name : ")
                phone=input("new  Phone : ")
                db.update_table(uid,username,phone)
            elif choice==5:
                break
            else:
                print("invalid input")
        except Exception as e:
            print(e)
            print("invalid Details ! Try again")

if __name__== "__main__":
    main()
