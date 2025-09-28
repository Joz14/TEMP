import tkinter as tk
import hashlib
import time 
from .game import * 

class login(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self.create_widgets()

    #creats the my login window 
    def create_widgets(self):
        self.user = tk.Label(self ,text="Username").grid(row=0)
        self.password = tk.Label(self ,text="Password").grid(row=1)
        self.user = tk.Entry(self)
        self.password = tk.Entry(self,show="*")
        self.user.grid(row=0, column=2)
        self.password.grid(row=1, column=2)
        self.show = tk.Button(self, text='LOGIN',fg ="green", command=self.checkcreds).grid(row = 3, column=1,sticky="N")
        self.quit = tk.Button(self, text="QUIT", fg="red",command=self.master.destroy).grid(row = 3, column=0,sticky="N")
        self.Newuser = tk.Button(self, text="NEW USER", command=self.newaccount).grid(row = 3, column=2,sticky="N")
    
    #function to check if user and password are correct 
    def checkcreds(self):
        user_name = self.user.get()
        

        user_password = self.password.get()
        #ask user for username and password
        if len(user_name) != 0 and len(user_password) != 0 :


            hashed_password = Hash(user_password)
        

            #opens the texfile and splits to seperate usernames and passwords
            for line in open("data/users.txt","r").readlines():
                user = line.split()

                #compares the usernames and passwords to the inputed username
                if user_name == user[0] and hashed_password == user[1]:
                    Game.user_name = user_name
                    self.master.destroy()
                    from . import game_loop
                    break
                    
                                                                                                                                                                                        
                else:
                    self.inccorect = tk.Label(self ,text="Incorect User or Password", fg="red").grid(row=4, column=0, columnspan=3)
        else:                                             
            self.inccorect = tk.Label(self ,text="Fields  Cannot  Be  Blank", fg="red").grid(row=4, column=0, columnspan=3)
    #def rungame(self):
       # import main 
    #function to create a new window GUI for account set up
    def newaccount(self):
        #initiates new window 
        self.new_window = tk.Toplevel(app)
        self.new_window.title("Create Account")
        self.new_window.info = tk.Label(self.new_window, text = "Please enter new username and password").grid(row=0, column=0, columnspan=2)

        #set up for all the labels and corresponding text boxs 
        self.new_window.new_user = tk.Label(self.new_window ,text="Username").grid(row=1, sticky="W")
        self.new_window.new_password = tk.Label(self.new_window ,text="Password").grid(row=2, sticky="W")
        self.new_window.new_password2 = tk.Label(self.new_window ,text="Re-Type Password").grid(row=3, sticky="W")

        self.new_window.new_user = tk.Entry(self.new_window)
        self.new_window.new_password = tk.Entry(self.new_window)
        self.new_window.new_password2 = tk.Entry(self.new_window)

        self.new_window.new_user.grid(row=1, column=1,sticky="W")
        self.new_window.new_password.grid(row=2, column=1,sticky="W")
        self.new_window.new_password2.grid(row=3, column=1,sticky="W")
        #adds funcitonal buttons of quit and a button to call the logic behind the interace 
        self.new_window.quit = tk.Button(self.new_window, text="QUIT", fg="red",command=self.new_window.destroy).grid(row = 4, column=0,sticky="W")
        self.new_window.test = tk.Button(self.new_window, text="create", command=self.create_account).grid(row = 4, column=1)


#fucntion for validating and adding a new account 
    def create_account(self):
        new_username= self.new_window.new_user.get()
        new_password= self.new_window.new_password.get()
        new_password2= self.new_window.new_password2.get()
        if len(new_username) != 0 and ord(new_username[0]) != 32:
            if len(new_password) != 0 and len(new_password2) != 0 and ord(new_password[0]) != 32:
                #proceds wi the rest of the function 
                if new_password != new_password2:
                    match, colour2= "passwords do not Match", "red"
                else:
                    match, colour2 = "passwords Are the Same !", "green"
                #seraches each line of the text file for the smae user name 
                    for line in open("data/users.txt","r").readlines():
                        username = line.split()
                        if new_username == username[0]:
                            taken, colour1 = "Username already Taken", "red"
                            break
                        else:
                            taken, colour1 = "Username is avaliable !", "green"
                    
                    user_taken = tk.Label(self.new_window,text=taken, fg=colour1).grid(row=6, column=0 ,columnspan=2)
                    
                    #will only allow a user to be created if username is free
                    #pass does not need to be checked as getting to the point reqires passwords to already match
                    if colour1 =="green":
                        account_created = tk.Label(self.new_window, text = "New account has been created").grid(row=8,column=0,columnspan=2)
                        hashed_password = Hash(new_password)
                        f = open("data/users.txt","a")
                        f.write("\n"+new_username+" "+hashed_password)
                        f.close()

                pass_dont_match = tk.Label(self.new_window,text=match, fg=colour2).grid(row=7, column=0 ,columnspan=2)
            else:
                empty = tk.Label(self.new_window,text="Password can't be Blank", fg="red").grid(row=6, column=0 ,columnspan=2)    
        else:
            empty = tk.Label(self.new_window,text="Username Can't' be Blank", fg="red").grid(row=7, column=0 ,columnspan=2)

#hashes any given text when called      
def Hash(UserPassword):
    salt = "CHESS"
    password = UserPassword + salt 
    hashed_pass = hashlib.md5(password.encode())
    print(hashed_pass.hexdigest())
    return hashed_pass.hexdigest()
           
def run():
    root = tk.Tk()
    app = login(master=root)
    app.mainloop()

if __name__ == "__main__":
    run()



