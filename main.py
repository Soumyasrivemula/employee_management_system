import mysql.connector

mydb = mysql.connector .connect(
    host="localhost",
    user="root",
    password="HP_ULTRA@5",
    database="employee_management"
)

cursor = mydb.cursor()

print("Database connected successfully!")

def add_employee():


    name=input("Enter employee name: ")
    email=input("Enter employee email: ")
    department=input("Enter department: ")
    salary=float(input("Enter salary: "))
    query="""
    INSERT INTO employees (name,email, department, salary)
    VALUES (%s, %s, %s, %s)
""" 
    values = (name, email, department, salary)
    cursor.execute(query, values)
    mydb.commit()
    print("Employee added successfully!")


def view_employees():
       cursor.execute("SELECT * FROM employees")
       rows = cursor.fetchall()
       for row in rows:
              print(row)
       if not rows:
              print("No employees found!")
              

def delete_employee():
       
       emp_id=int(input("Enter employee Id to delete: "))
       query="DELETE FROM employees WHERE employee_id = %s"
       values = (emp_id,)
       cursor.execute(query, values)
       mydb.commit()
       if cursor.rowcount>0:
              print("Employee deleted successfully!")
       else:
              print("Employee ID not found!")

def update_employee():
       
       emp_id=int(input("Enter employee Id to update: "))
       print("what do you want to update?")
       print("1. Name only")
       print("2. Email only")
       print("3. Department only")
       print("4. Salary only")
       print("5. All fields")
       choice = input("Enter choice(1-5): ")

       if choice == "1":
              new_name = input("Enter new name:" )
              query = "UPDATE employees SET name = %s WHERE employee_id = %s"
              values= (new_name, emp_id)
       elif choice == "2":
              new_email = input("Enter new email:" )
              query = "UPDATE employees SET email = %s WHERE employee_id = %s"
              values= (new_email, emp_id)
       elif choice == "3":
              new_department = input("Enter new department:" )
              query = "UPDATE employees SET department = %s WHERE employee_id = %s"
              values= (new_department, emp_id)

       elif choice == "4":
              new_salary = input("Enter new salary:" )
              query = "UPDATE employees SET salary = %s WHERE employee_id = %s"
              values= (new_salary, emp_id)

       elif choice == "5":
              new_name = input("Enter new name: " )
              new_email = input("Enter new email: " )
              new_department = input("Enter new department: " )
              new_salary = input("Enter new salary: " )
              query = "UPDATE employees SET name = %s, email = %s, department = %s, salary = %s" " WHERE employee_id = %s"
              values=(new_name, new_email, new_department, new_salary, emp_id)

       else:
              print("Wrong choice!")
              return




       cursor.execute(query, values)
       mydb.commit()
       if cursor.rowcount>0:
              print("Employee updated successfully!")
       else:
              print("Employee ID not found!")


# MAIN MENU
while True:
       print("\n---Employee Management System---")
       print("1.Add Employee")
       print("2.View Employees")
       print("3.Delete Employee")
       print("4.Update Employee")
       print("5.Exit")
       choice= input("Enter your choice (1-5): ")


       if choice == "1":
              add_employee()
       elif choice == "2":
              view_employees()
       elif choice == "3":
              delete_employee()
       elif choice == "4":
              update_employee()
       elif choice == "5":
              print("Bye!")
              break
       else:
              print("Invalid choice!")
              
       
       



