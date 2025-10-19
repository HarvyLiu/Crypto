s=input("code:")
for rot in range(26):
    result = ""
    for letter in s:
        if letter == " ":
            result = result + " "
            continue
        y = ord(letter) + rot
        if y > 90:
                y = y - 26
        result = result + chr(y)
    print(result)

