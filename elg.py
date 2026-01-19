import time
import random
import secrets
import math

from bmath import *
from bcrypt import *
from primes import *
from elc import curve_define


class Elgamal:

    def __init__(
            self, a=None, p=None, g=None, size=300, method="secure", seed=42):
        if method in ["seed", "fast"]:
            self.func = lambda x: random.randint(2, x)
        else:
            self.func = lambda x: secrets.randbelow(x)

        if p is None:
            p = methods[method](size, seed)
        self.prime = p
        size = int(math.log10(p))

        if g is None:
            g = find_prim(method, self.prime)
        self.root = g

        if a is None:
            a = p + 1
            while a > p:
                print(a)
                a = methods[method](size, seed)
        self.alpha = a


    def return_pkey(self):
        return pow2(self.root, self.alpha, self.prime)


    def encrypt(self, mes):
        messes = convert_str(mes, self.prime)
        return [self.encrypt_one(mes) for mes in messes]


    def encrypt_one(self, mes):
        k = 1
        while gcd(self.prime - 1, k) == 1:
            k = self.func(self.prime - 2)

        x = pow2(self.root, k, self.prime)
        y = (mes * pow2(self.return_pkey(), k, self.prime)) % self.prime
        return (x, y)


    def decrypt(self, cip, typ=convert_ints):
        out = []
        for x, y in cip:
            pw = pow2(x, self.prime - 1 - self.alpha, self.prime)
            out.append((y * pw) % self.prime)
        out = typ(out)
        return out


    def sign(self, mes):
        h_mes = hash_func(str(mes)) % self.prime
        k = 2
        while gcd(self.prime - 1, k) != 1:
            k = self.func(self.prime - 2)

        r = pow2(self.root, k, self.prime)
        mk = gcd_long(self.prime - 1, k)[1]
        s = mk * (h_mes - int(self.alpha) * int(r))
        return r, s % (self.prime - 1)


    def verify(self, sig, mes):
        h_mes = hash_func(str(mes)) % self.prime
        if isinstance(mes, int):
            h_mes = mes

        r, s = sig
        lhs = pow2(self.return_pkey(), int(r), self.prime)
        lhs *= pow2(r, s, self.prime)
        lhs %= self.prime
        rhs = pow2(self.root, h_mes, self.prime)
        return lhs == rhs


    def return_public(self):
        return {"p": self.prime, "g": self.root, "y": self.return_pkey()}



class ElgamalEncrypt(Elgamal):

    def __init__(self, p=None, g=None, y=None, method="secure"):
        if method in ["seed", "fast"]:
            self.func = lambda x: random.randint(2, x)
        else:
            self.func = lambda x: secrets.randbelow(x)
        self.prime = p
        self.root = g
        self.public = y


    def return_pkey(self):
        return self.public


    def decrypt(self, *_):
        return "Invalid command for encrypt only system"


    def sign(self, *_):
        return "Invalid command for encrypt only system"



class ElgSystem(AsymSystem):

    def self_system(self, s_kwargs):
        self.self_sys = Elgamal(**s_kwargs)


    def other_system(self, o_kwargs):
        self.other_sys = ElgamalEncrypt(**o_kwargs)



class ElgESign(Elgamal):

    def __init__(
            self, a=None, p=None, g=None, size=300, method="secure", seed=42):
        super().__init__(a, p + 1, g, method=method)


    def encrypt(self, *_):
        return "Invalid command for signature only system"

    def decrypt(self, *_):
        return "Invalid command for signature only system"



def test1():
    sys = Elgamal()
    mes = "Hello world"
    c = sys.encrypt(mes)
    s = sys.sign(mes)
    m = sys.decrypt(c)
    print(m)
    print(sys.verify(s, m))

    start = time.time()
    u1, u2 = establish(ElgSystem)
    print(time.time() - start)
    mid = time.time()
    m = "Hello World"
    c = u1.send(m)
    print(u2.recive(*c))
    print(time.time() - mid)
    print(time.time() - start)


def test2():
    start = time.time()
    u1, u2 = establish(ElgSystem)
    print(time.time() - start)
    mid = time.time()
    m = "Hello World"
    c = u1.send(m)
    print(u2.recive(*c))

    curve = curve_define("f", 1, -1, p=7)
    p1 = curve(1, 1)
    sys = ElgESign(3, 11, p1)
    s = sys.sign(m)
    print(sys.verify(s, m))


if __name__ == "__main__":
    #test1()
    test2()
