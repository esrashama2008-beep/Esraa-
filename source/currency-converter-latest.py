from tkinter import*#يستخدم لاظهار الواجهة الرسومية 
root=Tk()
root.title("Currency Conversion Software")#اسم الواجهة
root.geometry("600x600+100+100")
def USD():
   d= float(ent.get())
   cost=float (d)*0.70+ (0.03*float (d))
   rut.config(text=f"cost in dollars:{cost}")#تحويل العملة من الدينار الاردني الى الدولار الامريكي
def YEN():
   d= float (ent.get())
   cost=float (d)*0.0048+(0.03*float (d))
   rut.config(text=f"cost in YEN:{cost}")#تحويل العملة من الدينار الاردني الى الن الياباني
def ERU():
   d=float(ent.get())
   cost=float (d)*0.77+(0.03*float(d))
   rut.config(text=f"cost in Euro:{cost}")#تحويل العملة من الدينار الاردني الى اليورو الاوروبي
def LIR():
   d=float(ent.get())
   cost= float(d)*0.023+(0.03* float(d))#تحويل العملة من الدينار الاردني الى الليرة التركيةي
   rut.config(text=f"cost in lira:{cost}")
p=Label (root, text="Enter the Jordanian currency ",fg="black", bg="white", font="arial 10 bold")
p.place( x = 185, y = 20 )
ent=Entry (root, bd=0,bg="grey", font="arial 11 ",width="24")
ent.place ( x = 185, y = 50 )
but1=Button (root, text="US Dollar", bg="Lightblue", command=USD,width="21")
but1.place ( x = 200 , y = 90)
but2=Button (root, text="Japanese Yen", bg="Lightblue", command=YEN,width="21")
but2.place ( x = 200, y = 120)
but3=Button (root, text="European Euro", bg="Lightblue", command=ERU,width="21")
but3.place ( x = 200, y = 155)
but4=Button (root, text="Turkish Lira",bg="Lightblue", command=LIR,width="21")
but4.place ( x = 200, y = 190)
rut=Label (root, text="", font="arial 10 bold", bg="White",width="100")
rut.pack(padx=100, pady=250,side= TOP)
                                                                                                                               
root.mainloop ()
