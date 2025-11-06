visited = []
queue = []

operations = ["Empty_left", "Empty_right", "Fill_left", "Fill_right", "Trans_left", "Trans_right"]

queue.append("0")
queue.append("0")

X = int(input("Enter the maximum capacity of JUG1: "))
Y = int(input("Enter the maximum capacity of JUG2: "))

print("Enter the goal condition:")
x = int(input())
y = int(input())

while (len(queue) != 0):
    lcurr = int(queue.pop(0))
    rcurr = int(queue.pop(0))

    if (lcurr, rcurr) not in visited:
        print(lcurr, rcurr)
        visited.append(lcurr, rcurr)

        if (lcurr == x) and (rcurr == y):
            break

        for option in operations:

            if option == "Fill_left":
                temp_left = X
                temp_right = rcurr

            elif option == "Fill_right":
                temp_left = lcurr
                temp_right = Y

            elif option == "Empty_left":
                temp_left = 0
                temp_right = rcurr

            elif option == "Empty_right":
                temp_left = lcurr
                temp_right = 0

            elif option == "Trans_left":
                z = lcurr + rcurr

                if (z > X):
                    temp_left = X
                    temp_right = z-X

                else:
                    temp_left = z
                    temp_right = 0

            elif option == "Trans_right":
                z = lcurr + rcurr

                if (z > Y):
                    temp_left = z-Y
                    temp_right = Y

                else:
                    temp_left = 0
                    temp_right = z
                
            queue.append(temp_left)
            queue.append(temp_right)