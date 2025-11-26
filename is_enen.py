def even(a):
    b=''
    if a%2 == 0:
        b='чётное'
    else:
        b='нечётное'
    return print('Это число:', b)

def main():
    even(int(input('Введите число, которое хотите проверить на чётность: ')))
    print('')
if __name__ == "__main__":
    main()