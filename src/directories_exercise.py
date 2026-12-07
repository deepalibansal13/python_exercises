import os
import shutil


folder_name = "MyTestFolder"
relative = os.getcwd()

if os.path.exists(os.path.join(relative,"Doordash" , folder_name)):
    print(" path exists")
else:
    os.mkdir(os.path.join(relative,"Doordash" , folder_name))


#shutil.copy("test_examples.txt" , os.path.join(relative,"Doordash" , folder_name))


file_names = os.listdir(os.path.join(relative,"Doordash" , folder_name))
print(file_names)

if os.path.isfile(os.path.join(relative,"Doordash" , folder_name)):
    print( "its a file")
elif os.path.isdir(os.path.join(relative,"Doordash" , folder_name)):
    print("its a directory")

print(os.path.abspath("test_examples.txt"))

try:
    a=1/3
    c=4
except ZeroDivisionError as ex:
    print(ex)
except Exception as ex1:
    print(ex1)
else:
    print(a,c)
finally:
    print("exec completed")

try:
    file1 = open("test_examples.txt",'r')
    content = file1.read()
except FileNotFoundError:
    print("file not found")
except Exception as ex:
    print(ex)
else:
    print(content)
finally:
    if 'file1' in locals() and (not file1.closed()):
        print("file not closed")
        file1.close()

