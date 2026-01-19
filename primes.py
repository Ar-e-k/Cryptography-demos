import random
import time
import secrets

from bmath import *

def strong_test(num, base):
    pw = num - 1
    while pw % 2 == 0:
        if pow2(base, pw, num) in [1, -1]:
            pw //= 2
        else:
            return False
    return True


def u_double(u, v):
    return u * v


def u_next(p, u, v):
    return (p * u + v) / 2


def v_double(v, q, k):
    return v * v - 2 * q ** k


def v_next(p, d, u, v):
    return (d * u + p * v) / 2


def baillie_test(num):
    if not strong_test(num, 2):
        return False

    jacobi = lambda num, d: q_residue(d, num)
    j_symb = jacobi(num, 5)
    d = -5
    while j_symb != -1:
        d -= 1
        j_symb = jacobi(num, d)

    p = 1
    q = (d - 1) / 4

    u, v = 1, 1
    k = 1
    bn = bin(num)
    for i in str(bn):
        if i == 0:
            u = u_double(u, v)
            v = v_double(v, q, k)
            k *= 2
        u = u_next(p, u, v)
        v = v_next(p, d, u, v)

    print(k)


def miller_test(num, d, r):
    h_num = num // 2
    rd = random.randint(2, num - 2 + 1)
    x = pow2(rd, d, num)
    if x in [1, num - 1]:
        return True

    for _ in range(r - 1):
        x = (x * x) % num
        #x = min(x, abs(x - num)) * (h_num - x) // abs(h_num - x)
        if x == 1:
            return False
        if x == num - 1:
            return True

    return False


def check_prime(num, checks=7):
    hard = [2, 3, 5]
    if num in hard:
        return True

    if 0 in [num % i for i in hard] or num == 1:
        return False

    d = num - 1
    r = 0
    while d % 2 == 0:
        r += 1
        d //= 2

    for _ in range(checks):
        ch = miller_test(num, d, r)
        if not ch:
            return False
    return True


def rand_prime(mn, mx, func=random.randint):
    num = 0
    check = False
    while not check:
        num = func(mn, mx)
        ch = check_prime(num, 7)
        check = check or ch
    return num


def find_prim(method, prime):
    if method in ["seed", "fast"]:
        func = lambda x: random.randint(2, x)
    else:
        func = lambda x: secrets.randbelow(x)
    ch = False
    while not ch:
        num = func(prime) % prime
        if num in [0, 1]:
            continue
        ch = check_prim(num, prime)
    return num


def check_prim(num, prime):
    d = prime - 1
    r = 0
    while d % 2 == 0:
        r += 1
        d //= 2

    num = pow2(num, d, prime)
    for _ in range(r - 1):
        num = (num * num) % prime
        if num == 1:
            return False

    if num == prime - 1:
        return True
