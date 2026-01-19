import random
import secrets
import math

from bmath import *
from bcrypt import *
from primes import *
from elc import FPoint, check_point


class DiHe:

    methods = {
        "fast": lambda num, _: [None, random.randint(0, num)][1],
        "secure": lambda num, _: [None, secrets.randbelow(num)][1],
        "test": lambda num, seed: [
            random.seed(seed), random.randint(0, num)][1]
    }

    def __init__(self, p, g):
        self.prime = p
        self.root = g
        self.public = None


    def establish_con(self, num):
        if self.public is None:
            return "Invalid Request"
        key = pow2(num, self.public, self.prime)
        self.public = None
        return key


    def return_public(self, method="secure", seed=42):
        method = self.methods[method]
        pw = method(self.prime, seed)
        self.public = pw
        key = pow2(self.root, pw, self.prime)
        return key



def establish_dif(
        p=None, g=None, size=50, method="secure", seed=42):
    if p is None:
        p = methods[method](size, seed)

    if g is None:
        g = find_prim(method, p)
    elif g == "e":
        a = 0
        b = 0
        while 4 * a ** 3 + 27 * b ** 2 == 0:
            a = random.randint(-100, 100)
            b = random.randint(-100, 100)
            print(a, b)
        x = random.randint(0, p)
        while not check_point(x, a, b, p):
            x = random.randint(0, p)
        y = check_point(x, a, b, p)
        g = FPoint(x, y, a, p) #Ensure its large prime order?
        print("here", b, g.b())

    return [DiHe(p, g) for _ in range(2)]


def aes(key, mes):
    return mes


def cesar_enc(mes, key):
    key = key % 503
    return convert_str(mes, 1000 ** len(mes), ch=key)


def cesar_dec(cip, key):
    key = key % 503
    return convert_ints(cip, ch=key)


def baby_giant(root, md, num):
    mx = math.isqrt(md - 1) + 1
    b = [1]
    n = 1
    for _ in range(mx - 1):
        n = (n * root) % md
        b.append(n)

    i = 0
    n = num
    mult = pow2(root, -mx % (md - 1), md)
    while True:
        if n in b:
            j = b.index(n)
            return j + (i * mx)

        i += 1
        n = (n * mult) % md


def main():
    sys1, sys2 = establish_dif(size=300)

    num1 = sys1.return_public()
    num2 = sys2.return_public()

    key = sys1.establish_con(num2)
    mes = "Hello World"

    cip = cesar_enc(mes, key)

    rep_key = sys2.establish_con(num1)

    m = cesar_dec(cip, rep_key)
    print(m)


def main2():
    fsys1, fsys2 = establish_dif(g="e", size=8)
    num1 = fsys1.return_public()
    num2 = fsys2.return_public()

    key = fsys1.establish_con(num2)
    rep_key = fsys2.establish_con(num1)
    print(key, rep_key)
    print(key == rep_key)


if __name__ == "__main__":
    #main()
    main2()
