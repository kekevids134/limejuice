from itertools import product
import json

# lazy O(n) alg because it's only up to 9 ok :sob:
divisors = [sorted([0] + [i for i in range(-9, 9 + 1) if i != 0 and n % i == 0], key=abs) for n in range(0, 9 + 1)]
divisors[0] = [0]
lookup = [[y ** x for x in range(5 + 1)] for y in range(9 + 1)]
def poly_constructor(signs, coefficients):
    return lambda b: sum([signs[e] * coefficients[e] * lookup[b][e] for e in range(len(coefficients))])

numbers = [tuple([int(d) for d in str(x)][::-1]) for x in range(1_000_000)]

signs = [[[1] + list(s) for s in list(product([1, -1], repeat=k))] for k in range(6)]



def has_sol(coeff):
    for i in divisors[coeff[0]]:
        for s in signs[len(coeff) - 1]:
            if poly_constructor(s, coeff)(i) == 0:
                return True
    return False

algebraic = []
for num, coeff in enumerate(numbers):
    if num % 1000 == 0: print(num)
    if has_sol(coeff):
        algebraic.append(num)

with open("tables/algebraic.json", "w") as f:
    json.dump(algebraic, f, indent=4)