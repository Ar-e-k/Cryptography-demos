import math
import time
import itertools
import random
import numpy as np

from primes import *
from bmath import *
from bcrypt import fast_func


def factorise(num, size, p_size):
    a = math.ceil(math.sqrt(num))
    lis = [(a + i) ** 2 - num for i in range(size)]
    primes = [i for i in range(p_size) if check_prime(i) and q_residue(num, i)]
    prime_dic = dict(zip(primes, [0 for i in primes]))
    smooth = []
    for i in lis:
        check, fact = check_smooth(i, primes)
        if check:
            smooth.append([i, fact])

    mult = 1
    for prime, pw in smooth[0][1]:
        prime_dic[prime] = pw


def factorise2(num, size, p_size):
    a = math.ceil(math.sqrt(num))
    lis = [(a + i) ** 2 for i in range(size)]
    lis_mod = [i % num for i in lis]
    primes = [i for i in range(p_size) if check_prime(i) and q_residue(num, i)]
    smooth = []
    for i in range(size):
        check, fact = check_smooth(lis_mod[i], primes)
        if check:
            smooth.append([lis[i], fact])

    mult = 1
    pw_mult = 1
    i = 0
    while math.sqrt(pw_mult) != int(math.sqrt(pw_mult)) or pw_mult == 1:
    #for num, pws in smooth:
        n = smooth[i][0]
        pws = smooth[i][1]
        print(n, pws)
        return None
        mult *= n
        for prime, pw in pws:
            pw_mult *= (prime ** pw)
        i += 1
    print(mult % num == pw_mult % num)
    print(math.isqrt(mult) % num == math.isqrt(pw_mult) % num)
    #print(gcd(mult - pw_mult, num))
    dif = (math.isqrt(mult) % num) - (math.isqrt(pw_mult) % num)
    print(dif, dif % num)
    print(gcd(dif, num))


def factorise3(num, p_size, k=1):
    if k == 1 and num == math.isqrt(num) ** 2:
        return math.isqrt(num)
    a = math.isqrt(num) + k
    primes = [i for i in range(p_size) if check_prime(i)]# and q_residue(num, i)]

    mult = 1
    pw_mult = 1
    #smooths, all_pws = [], []
    while (math.isqrt(pw_mult) ** 2) != pw_mult or (
            math.isqrt(mult) % num == math.isqrt(pw_mult) % num
    ):
        n, pws, a = gen_smooth(num, a, primes)
        #smooths.append(n)
        #all_pws.append(pws)
        mult *= n
        for prime, pw in pws:
            pw_mult *= (prime ** pw)

    dif = (math.isqrt(mult) % num) - (math.isqrt(pw_mult) % num)
    ret = gcd(dif, num)
    if ret == 1:
        print(k)
        return factorise3(num, p_size, k + 1)
    return ret, num // ret


def factorise4(num, pwm=0.5):
    pw = math.sqrt(math.log(num) * math.log10(math.log(num)))
    pw *= pwm
    p_size2 = np.e ** pw
    p_size = int(p_size2) + 1
    print(p_size)
    # p_size = 115

    if num == math.isqrt(num) ** 2:
        return math.isqrt(num)
    a = math.isqrt(num) + 1
    primes = [i for i in range(p_size + 1) if check_prime(i)]
    m = len(primes)
    print(primes)
    print(m)

    tims = np.zeros(2)
    smooths = []
    while len(smooths) != (m + 1) and True:
        n, pws, a, t = gen_smooth(num, a, primes)
        tims += t

        pw = 1
        for p in pws:
            pw *= p
        smooths.append([n, pw])
    print(smooths)

    print(a - math.isqrt(num))
    print(tims)

    for i in range(2, m + 1):
        options = itertools.combinations(smooths, i)
        for smooth in options:
            mult, pw_mult = compute_smooth(smooth)
            if check_power(mult, pw_mult, num):
                dif = (math.isqrt(mult) % num) - (math.isqrt(pw_mult) % num)
                ret = gcd(dif, num)
                if ret == 1:
                    continue
                print(i)
                return ret, num // ret

    print("here")
    return "Fail"


def compute_smooth(nums):
    mult, pw_mult = 1, 1
    for m, p in nums:
        mult *= m
        pw_mult *= p
    return mult, pw_mult


def check_power(mult, pw_mult, num):
    if pw_mult != math.isqrt(pw_mult) ** 2:
        return False
    mult = math.isqrt(mult)
    pw_mult = math.isqrt(pw_mult)
    if pw_mult % num == mult % num or pw_mult == -mult % num:
        return False
    return True


def gen_smooth(num, a, primes):
    pw = 0
    ch = 0
    while True:
        start = time.time()
        md = (a * a) % num
        pw += (time.time() - start)
        start = time.time()
        check, fact = check_smooth(md, primes)
        ch += (time.time() - start)
        if check:
            return a * a, fact, a + 1, np.array([pw, ch])
        a += 1


def check_smooth(num, primes):
    if num == 1:
        return False, []
    out = []
    for prime in primes:
        '''
        pw = gcd(num, prime ** int(math.log(num) + 1))
        num //= pw
        out.append(pw)
        continue
        #'''
        pw = 1
        while num % prime == 0:
            num //= prime
            pw *= prime
        out.append(pw)

    if num == 1:
        return True, out
    return False, out


def factor(num, lis):
    for n in lis:
        if gcd(num, n) != 1:
            return True
    return False


def test_factorise(size, func="good", **kwargs):
    random.seed(6942)
    if func == "good":
        func = factorise4
    elif func == "brute":
        func = factorise3
    lis = [fast_func(size) for _ in range(2)]
    num = lis[0] * lis[1]
    start = time.time()
    res = func(num, **kwargs)
    end = time.time()
    print(res)
    return sorted(list(res)) == sorted(lis), end - start


if __name__ == "__main__":
    print(test_factorise(6, pwm=0.7))
