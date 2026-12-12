import json

command = input("command?")

openParenthesis = 0
closedParenthesis = 0

for i in range(len(command)):
    if command[i] == "(":
        openParenthesis = i
    elif command[i] == ")":
        closedParenthesis = i

action = ""
info = ""

for i in range(openParenthesis+1, closedParenthesis):
    if not command[i] == "\"":
        info+=command[i]

for i in range(0, openParenthesis):
    action+=command[i]

if action == "print":
    print(info)
elif action == "input":
    input(info)
else:
    print("Error")