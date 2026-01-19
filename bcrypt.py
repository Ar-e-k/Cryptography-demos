import random
import secrets
import hashlib

from primes import *


def seed_func(size, seed):
    random.seed(seed)
    return fast_func(size)


def fast_func(size, *_):
    func = random.randint
    return rand_prime(10 ** (size - 1), 10 ** size, func=func)


def secure_func(size, *_):
    func = lambda a, _: secrets.randbelow(a)
    return rand_prime(10 ** (size + 1), None, func=func)


def convert_str(mes, size, ch=0):
    out = []
    chunk = "1"
    for i in str(mes):
        new = str(ord(i) + ch)
        while len(new) != 3:
            new = "0" + new
        if int(chunk + new) > size:
            out.append(int(chunk))
            chunk = "1"
        chunk += new
    out.append(int(chunk))
    return out


def convert_ints(nums, ch=0):
    out = ""
    for num in nums:
        out += convert_int(num, ch)
    return out


def convert_int(num, ch=0):
    num = str(num)[1:]
    out = ""
    for i in range(0, len(num), 3):
        out += chr(int(num[i:i + 3]) - ch)
    return out


def ret_str(lis):
    out = ""
    for i in lis:
        out += str(i)
    return out


def hash_func(mes):
    hs = hashlib.sha256()
    hs.update(repr(mes).encode())
    return int(hs.hexdigest(), 16)


def establish(system):
    usr1 = User(system)
    usr2 = User(system, o_kwargs=usr1.return_self())
    usr1.change(o_kwargs=usr2.return_self())
    return usr1, usr2



class User:

    def __init__(self, system, **kwargs):
        self.system = system(**kwargs)


    def send(self, mes):
        sign = self.system.sign(mes)
        cip = self.system.encrypt(mes)
        return cip, sign


    def recive(self, cip, sig):
        mes = self.system.decrypt(cip)
        ver = self.system.ch_sign(sig, mes)
        return mes, ver


    def change(self, **kwargs):
        self.system.change(**kwargs)


    def return_self(self):
        return self.system.return_public()



class AsymSystem:

    def __init__(self, s_kwargs={}, o_kwargs={}):
        self.self_system(s_kwargs)
        self.other_system(o_kwargs)


    def self_system(self, s_kwargs):
        return "Overwrite"


    def other_system(self, o_kwargs):
        return "Overwrite"


    def encrypt(self, mes):
        return self.other_sys.encrypt(mes)


    def decrypt(self, mes):
        return self.self_sys.decrypt(mes)


    def sign(self, mes):
        return self.self_sys.sign(mes)


    def ch_sign(self, sig, mes):
        return self.other_sys.verify(sig, mes)


    def change(self, s_kwargs=None, o_kwargs=None):
        if o_kwargs is not None:
            self.other_system(o_kwargs)
        if s_kwargs is not None:
            self.self_system(s_kwargs)


    def return_public(self):
        return self.self_sys.return_public()



methods = {
    "fast": lambda *x: fast_func(*x),
    "secure": lambda *x: secure_func(*x),
    "test": lambda *x: seed_func(*x)
}
