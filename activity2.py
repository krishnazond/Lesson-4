Amount=int(input("enter the amount you want to withdraw"))
note_1=Amount//100
note_2=(Amount%100)//50
note_3=((Amount%100)%50)//10
print("notes for 100 rupees:",note_1)
print("notes for 50 rupees:", note_2)
print("notes for 10 rupees:", note_3)
