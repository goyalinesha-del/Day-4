Amount=int(input("Amount for widhdraw:"))
note1=Amount//100
note2=(Amount%100)//50
note3=((Amount%100)%50)//10
print("The notes of 100 Rs, 50 Rs and 10 rs are as follows:-")
print("100 rs", note1, "50rs", note2, "10rs", note3)