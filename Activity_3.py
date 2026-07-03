#Calculating obtained percentage of marks
maths=int(input("Kindly enter your Maths marks\n"))
eng=int(input("Kindly enter your English marks\n"))
evs=int(input("Kindly enter your EVS marks\n"))
hindi=int(input("Kindly enter your Hindi marks\n"))
comp=int(input("Kindly enter your Computer marks\n"))
a=int(input("Kindly enter maximum marks\n"))
print(((maths/a + comp/a + eng/a + evs/a + hindi/a)/5)*100)