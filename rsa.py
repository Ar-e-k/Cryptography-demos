import time
import numpy as np

from bmath import *
from bcrypt import *
from primes import *
from factorise import *


class RSA:

    def __init__(self, p=None, q=None, e=65537, size=300, method="secure", seed=42):
        if p is None or q is None:
            p = methods[method](size, seed)
            q = methods[method](size, seed + 1)
        self.pair = (p, q)
        self.public_key = e


    def change_pair(self, p, q):
        self.pari = (p, q)


    def change_key(self, e):
        self.public_key = e


    def private_key(self):
        phi = (self.pair[0] - 1) * (self.pair[1] - 1)
        return pow(self.public_key, -1, phi)


    def public_num(self):
        return self.pair[0] * self.pair[1]


    def encrypt(self, mes, typ=convert_str):
        messes = typ(mes, self.public_num())
        return [pow2(mes, self.public_key, self.public_num()) for mes in messes]


    def decrypt(self, cips, typ=convert_ints):
        pw = self.private_key()
        num = self.public_num()
        out = [pow2(cip, pw, num) for cip in cips]
        out = typ(out)

        return out


    def sign(self, mes):
        h_mes = hash_func(str(mes)) % self.public_num()
        s = pow2(h_mes, self.private_key(), self.public_num())
        return s


    def verify(self, sig, mes):
        m = pow2(sig, self.public_key, self.public_num())
        h_mes = hash_func(str(mes)) % self.public_num()
        return m == h_mes


    def return_public(self):
        return {"e": self.public_key, "n": self.public_num()}



class RSEncrypt(RSA):

    def __init__(self, e=65537, n=None):
        self.public_key = e
        self.num = n


    def public_num(self):
        return self.num


    def decrypt(self, *_):
        return "Invalid command for encrypt only system"


    def sign(self, *_):
        return "Invalid command for encrypt only system"



class RSASystem(AsymSystem):

    def self_system(self, s_kwargs):
        self.self_sys = RSA(**s_kwargs)


    def other_system(self, o_kwargs):
        self.other_sys = RSEncrypt(**o_kwargs)



def break_rsa(n, e):
    p, q = factorise4(n)
    return RSA(p=p, q=q, e=e)


def main():
    start = time.time()
    u1, u2 = establish(RSASystem)
    print(time.time() - start)
    mid = time.time()
    m = "Hello World"
    c = u1.send(m)
    print(c)
    print(u2.recive(*c))
    print(time.time() - mid)
    print(time.time() - start)


if __name__ == "__main__":
    main()
