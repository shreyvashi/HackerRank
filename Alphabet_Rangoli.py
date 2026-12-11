def print_rangoli(size):
    # your code goes here
    alphabhet = [chr(i) for i in range(97 , 97 + size)]
    alphabhet = alphabhet[:size]
    indices = list(range(size))
    indices = indices[:-1] + indices[::-1]
    for i in indices:
        start_index = i + 1
        original = alphabhet[-start_index:]
        reverse = original[::-1]
        row = reverse + original[1:]
        row = "-".join(row)
        width = size * 4 - 3
        row = row.center(width, "-")
        print(row)
        

if __name__ == '__main__':
    n = int(input())
    print_rangoli(n)