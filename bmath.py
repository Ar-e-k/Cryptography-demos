import math


def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


def gcd_long(a, b):
    if b == 0:
        return a, 0, 1

    divisor, x1, y1 = gcd_long(b, a % b)
    x = y1 - (a // b) * x1
    y = x1

    return divisor, x, y


def pow2(base, pw, num):
    binary = bin(pw)
    #out = base // base
    out = base ** 0

    offset = 0
    for pos, i in enumerate(str(binary)[:1:-1]):
        if i == "1":
            part = pow_sub(base, pos - offset, num)
            base = part
            offset = pos
            out = (out * part) % num

    return out


def pow_sub(base, pw, num):
    for _ in range(pw):
        base = (base * base) % num
    return base


def q_residue(num, p):
    return pow2(num, (p - 1) // 2, p) == 1
    if num == 2:
        return (-1) ** ((p * p - 1) / 8)
    num = num % p
    c = (-1) ** (((p - 1) * (num - 1) // 4))
    return c * q_residue(p, num)


def basify(num, p, mx=None):
    if mx is None:
        mx = int(math.log(num, p))

    lis = []
    for i in range(mx, -1, -1):
        print(i)
        pw = p ** i
        lis.append(num // pw)
        num %= pw
    return lis


class Sqrt:

    def __init__(self, num):
        pass



def format_rat(func):
    def wrapper(self, other):
        if isinstance(other, int):
            other = Rational(other, 1)
        elif isinstance(other, float):
            num = str(other).split(".")
            num = 10 ** len(num)
            other = Rational(other * num, num)
            other.rationalise()
        elif isinstance(other, Rational):
            pass
        else:
            raise TypeError

        return func(self, other)
    return wrapper



class Rational:

    def __init__(self, x, y):
        self.x = int(x)
        self.y = int(y)


    def numerator(self):
        return self.x


    def denominator(self):
        return self.y


    def rationalise(self):
        divisor = gcd(self.x, self.y)
        self.x //= divisor
        self.y //= divisor


    def return_new(self, x, y):
        ret = Rational(x, y)
        ret.rationalise()
        return ret


    @format_rat
    def __add__(self, other):
        x = (self.x * other.y) + (other.x * self.y)
        y = self.y * other.y
        return self.return_new(x, y)


    __radd__ = __add__

    @format_rat
    def __sub__(self, other):
        x = (self.x * other.y) - (other.x * self.y)
        y = self.y * other.y
        return self.return_new(x, y)


    def __rsub__(self, other):
        return -self + other


    @format_rat
    def __mul__(self, other):
        x = self.x * other.x
        y = self.y * other.y
        return self.return_new(x, y)


    __rmul__ = __mul__

    @format_rat
    def __truediv__(self, other):
        x = self.x * other.y
        y = self.y * other.x
        return self.return_new(x, y)


    def __pow__(self, other):
        if not isinstance(other, int):
            raise TypeError
        x = self.x ** other
        y = self.y ** other
        return self.return_new(x, y)


    @format_rat
    def __eq__(self, other):
        self.rationalise()
        other.rationalise()
        return self.x == other.x and self.y == other.y


    def __neg__(self):
        return self * -1


    def __str__(self):
        if self.y == 1:
            return str(self.x)
        return str(self.x) + "/" + str(self.y)


    def __float__(self):
        return self.x / self.y


    def is_integer(self):
        if self.y == 1:
            return True
        return False



def format_mod(func):
    def wrapper(self, other):
        if isinstance(other, int):
            val = other
        elif isinstance(other, Modulo):
            if self.mod != other.mod:
                raise TypeError
            val = other.num
        else:
            raise TypeError
        return func(self, val)
    return wrapper



class Modulo:

    def __init__(self, num, mod):
        self.num = num
        self.mod = mod
        self.normalise()


    def normalise(self):
        self.num %= self.mod


    @format_mod
    def __add__(self, other):
        return Modulo(self.num + other, self.mod)


    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)


    def __rsub__(self, other):
        return -self + other


    @format_mod
    def __mul__(self, other):
        return Modulo(self.num * other, self.mod)


    __rmul__ = __mul__

    @format_mod
    def __truediv__(self, other):
        divisor, a, b = gcd_long(other, self.mod)
        if divisor != 1:
            return False
        return Modulo(self.num * b, self.mod)


    @format_mod
    def __rtruediv__(self, other):
        divisor, a, b = gcd_long(self.num, self.mod)
        if divisor != 1:
            return "Not reversable"
        return Modulo(other * b, self.mod)


    def __pow__(self, other):
        if not isinstance(other, int):
            raise TypeError
        return Modulo(pow2(self.num, other, self.mod), self.mod)


    def __mod__(self, other):
        return self


    def __rmod__(self, other):
        return other


    def __eq__(self, other):
        if isinstance(other, (int, float)):
            return self.num == other
        if isinstance(other, Modulo):
            return self.mod == other.mod and self.num == other.num
        return False


    def __neg__(self):
        return Modulo(-self.num, self.mod)


    def __str__(self):
        return str(self.num) + " mod " + str(self.mod)


    def __int__(self):
        return int(self.num)


    def sqrt(self):
        for i in range(1, self.mod):
            if q_residue((i * i) % self.mod - self.num, self.mod):
                break



if __name__ == "__main__":
    print(basify(2232, 5, 6))
