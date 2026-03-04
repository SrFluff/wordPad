import os
import sys
sys.argv.pop(0)
def cls():
    os.system("clear")
buffer = ""
if len(sys.argv) > 0:
    f = open(sys.argv[0],"r")
    buffer = f.read()
    f.close()
temp = buffer.split("\n")[:-1]
mode = "normal"

while True:
    cls()
    i = 0
    while i < len(temp):
        print("\033[2m" + str(i) + ".\033[0m " + temp[i])
        i += 1
    b = input(f"({mode}):")
    if mode == "insert":
        if b == "exit":
            mode = "normal"
        else:
            temp.append(b)
    elif mode == "replace":
        if b != "exit":
            try:
                z = int(b)
                if len(temp) > z:
                    b = input("(new text): ")
                    temp[z] = b
            except Exception as err:
                cls()
                print(f"Error: {err}")
                input()
        else:
            mode = "normal"
    elif mode == "normal":
        if b == "i":
            mode = "insert"
        elif b == "r":
            mode = "replace"
        elif b == "q" or b == "exit":
            exit()
        elif b == "wq":
            if len(sys.argv) == 0:
                cls()
                name = input("Save as: ")
                if name != "":
                    f = open(name,"w")
                    f.write("\n".join(temp) + "\n")
                    f.close()
                    exit()
            else:
                f = open(sys.argv[0],"w")
                f.write("\n".join(temp) + "\n")
                f.close()
                exit()
        elif b == "d":
            mode = "delete"
        elif b == "help":
            cls()
            print("Insert mode: Run 'i' to enter, automatically appends text typed")
            print("Delete mode: Run 'd' to enter, deletes specified lines")
            print("Normal mode: Run 'exit' in other modes to return here")
            print("Replace mode: Run 'r' to enter, replace a specific line with a new string.")
            input()
    elif mode == "delete":
        if not b == "exit":
            try:
                z = int(b)
                if len(temp) > z:
                    temp.pop(z)
            except Exception as err:
                cls()
                print(f"Error: {err}")
                input()
        else:
            mode = "normal"
