translator = {"M": 1000,"D": 500,"C": 100, "L": 50, "X": 10, "V": 5, "I": 1}

def conver_to_roman(n: int)-> str:
    r = ""
    for letter in translator:
        while n >= translator[letter]:
            r += letter
            if r.count(letter) == 4:
                r = r.strip(letter)
                r += letter + list(translator)[list(translator).index(letter) - 1]
                if r.count(list(translator)[list(translator).index(letter) - 1]) == 2:
                    r = r.strip(letter + list(translator)[list(translator).index(letter) - 1])
                    r +=  letter + list(translator)[list(translator).index(letter) - 2]
            n -= translator[letter]
    return r

def convert_to_number(r: str):

    n = 0
    vals = []

    letter_count = 0
    last_letter = ""
    for letter in r:

        vals.append(translator[letter])

        if letter in ("V", "L", "D") and r.count(letter) > 1:
            return "Not a valid roman numeral"
        elif letter in ("I","X","C", "M"):
            if last_letter == letter:
                letter_count += 1
                if letter_count > 2:
                    return "Not a valid roman numeral"
            else:
                letter_count = 0
        last_letter = letter
        
    for i in range(len(vals)):
        if i+1 < len(vals):
            if vals[i] < vals[i+1]:
                if vals[i] not in (5,50,500) and (vals[i+1] in (vals[i]*5,vals[i]*10)):
                    n -= vals[i]
                else:
                    return "Not a valid roman numeral"
            else:
                n+= vals[i]
        else:
            n += vals[i]

    return n



while True:
    choice = input("Do you want to convert a number to roman numerlals (1) or a roman numeral to a number (2)? or e(x)it: ")
    if choice == "x":
        exit()
    elif choice in ("1","2"):
        if choice == "1":
            numb = input("Enter number to convert or e(x)it: ")
            if numb.lower() == "x":
                exit()
            while numb.isdigit() == False:
                numb = input("Enter number to convert e(x)it: ")
                if numb.lower() == "x":
                    exit()
            
            numb = int(numb)
            if numb >= 4000:
                print("Numbers higher than 3999 con not be writen in roman numerals.")
                continue

            print(conver_to_roman(numb))
        else:
            r = input("Enter number to convert or e(x)it: ")
            if r == "x":
                exit()
            r = r.upper()
            for letter in r:
                if letter not in translator:
                    print("Enter a valid input.")
                    r = input("Enter number to convert or e(x)it: ")
            print(convert_to_number(r))
    else:
        print("Enter a valid input.")
