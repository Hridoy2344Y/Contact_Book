ask=input("What do you want to do \n If you want to search a contact then press 's' \n If you want to add a new contact then press 'a' ").lower()
book={'Hridoy':9101349321, 'Mohan': 8635791474, 'Gunjan': 4562114597, 'Abhigyan': 1245561992}
if ask=="s":
    name =input("Enter the name: ").capitalize()
    user1=book.get(name)
    print(f"The no. is: {user1}")
elif ask=="a":
    name1=input("Enter name: ").capitalize()#This makes the first letter capital and other small
    num=int(input("Enter no. : "))
    pair={name1:num}
    book.update(pair)
    print(f"{pair} added to Contact Book")
else:
    print("Invalid \n Try again!")

view=input('Do you want to see the updated Contact Book?').lower()
if view=="yes":
    print(f"{book}")#This prints the updated Contact book
else:
    print("Ok bye")
