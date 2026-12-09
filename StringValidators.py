if __name__ == '__main__':
    s = input()
    a = False
    b = False
    c = False
    d = False
    e = False
    
    for char in s:
        if char.isalnum():
            a = True
        if char.isalpha():
            b = True
        if char.isdigit():
            c = True
        if char.islower():
            d = True
        if char.isupper():
            e = True
        
    print(a)
    print(b)
    print(c)
    print(d)
    print(e)