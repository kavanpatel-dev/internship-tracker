count = 0
while True:
    company = input("Enter a company name : ")
    if company == "Quit":
        print("program Stoped!")
        break
    print("Company Name : ",company)
    status = input("Enter a application name : ")
    if status == "Applied":
        print("Application Submitted")
    elif status == "Interview":
        print("Interview Scheduled")
    elif status == "Rejected":
        print("Application Rejected")
    else:
        print("Invalid status")
    count += 1
print("Application count : ",count)
        