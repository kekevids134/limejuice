def digit(number, index):
    return int(str(number)[index])

def digit_count(number):
    return len(str(number))

def freqs(number):
    f = dict(zip(range(9 + 1), [0] * 9))
    for i in range(digit_count(number)):
        f[digit(number, i)] += 1
    return f