x = 10

for i in range(x):
    for j in range(x - i - 1):
        print(' ', end='')
    for k in range(2 * i + 1):
        if k == 0 or k == 2 * i or i == x - 1:
            print('*', end='')
        else:
            print(' ', end='')
    print()
