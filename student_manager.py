students = [] 
while True: 
  print("\n--- Student Manager ---")
  print("1. Add student") 
  print("2. Remove student") 
  print("3. Show student") 
  print("4. Search student") 
  print("5. Exit") 
  name = input("Choose an option:") 
  if name == "1": 
     name_2 = input("Enter student name:").lower()
     if name_2 not in students:
      students.append(name_2) 
      print(f"{name_2} added successfully") 
     else:
      print("Student already exists")
  elif name == "2": 
    name_2 = input("Enter student name to remove:").lower() 
    if name_2 in students: 
      students.remove(name_2) 
      print(f"{name_2} removed") 
    else: print("Student not found") 
  elif name == "3": 
    print("Students list:")
    if students: 
     for student in students: 
      print("-", student) 
    else:
      print("No students found")
  elif name == "4": 
    name_2 = input("Enter student name to search:").lower() 
    if name_2 in students: 
      print("Student found") 
    else: 
      print("Student not found") 
  elif name == "5": 
    print("Good bye") 
    break
  else: print("Invalid choice")