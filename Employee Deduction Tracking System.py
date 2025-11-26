while True:
    print("                                                                    ")
    print("Hello this is group 7")
    print("Please sign in below to show your salary and deducion")
    employees = ["Jomar", "Recsle", "Arianne", "Jayve", "Rovel"]
    passwords = ["Jomar@21", "Recsle@22", "Arianne@23", "Jayve@24", "Rovel@25"]
    minimum_salary = 461.0
    sss = 0.04
    ph = 0.02
    pagibig = 0.11

    employee = input("Enter your name: ")
    password = input("Enter your password: ")
    for x in range(5):
        if employee == employees[x]:
            if password == passwords[x]:
                days = int(input("Enter how many days you worked: "))

                salary = minimum_salary * days

                sss_deduction = salary * sss
                ph_deduction = salary * ph
                pagibig_deduction = salary * pagibig

                total_deduct = sss_deduction + ph_deduction + pagibig_deduction
                totalsalary = salary - total_deduct
                print("--------------Salary Details-----------------")
                print("Worked Days:", days)
                print("Minimum Salary:", minimum_salary)
                print("Total salary:", salary)
                print("------------------DEDUCTIONS------------------")
                print("SSS Deduction:", sss_deduction)
                print("PhilHealth Deduction:", ph_deduction)
                print("Pag-Ibig Deduction:", pagibig_deduction)
                print("Total Deduction:", total_deduct)
                print("Net Worth:", totalsalary)
                print("-----------------THANK YOU----------------------------")
                break
    else:
        print("-----Invalid Password or Username-----")
