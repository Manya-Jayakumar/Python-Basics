print("===== SMART STUDY REMINDER =====")
name = input("Enter your name: ")
subject = input("Which subject are you studying today? ")
topics = {
    'python':"Practice loops and functions",
    'maths':"Solve 5 problems",
    'physics':"Revise important formulas",
    'chemistry':"Study important reactions"
}
print("\nHello",name,"!")
if subject.lower() in topics:
    print("Your Task:",topics[subject.lower()])
else:
    print("Your task: Revise one important topic.")
print("\nKeep Learning! You can do it!")