from bmath import Rational, Modulo, q_residue, gcd


class Point:

    def __init__(self, x=None, y=None, a=0):
        self.point_x = x
        self.point_y = y
        self.a = a


    def x(self):
        return self.point_x


    def y(self):
        return self.point_y


    def b(self):
        b = self.y() ** 2 - self.x() ** 3 - self.a * self.x()
        return b


    def der(self):
        return 4 * self.a ** 3 + 27 * self.b() ** 2


    def lambda_same(self):
        return (3 * self.x() ** 2 + self.a) / (2 * self.y())


    def mu(self, lam):
        return self.y() - lam * self.x()


    def check_lam(self, *_):
        return False


    def __add__(self, other):
        if other == Identity():
            return self
        if not isinstance(other, Point):
            raise TypeError
        if self.ret_curve() != other.ret_curve():
            return "Cannot add points on different curves"
        if self.x() == other.x():
            if self.y() == -other.y():
                return Identity()
            if self.y() == other.y() and self.y() != 0:
                lam = self.lambda_same()
                rem = self.y() * 2
            else:
                print("interesting")
                return None
        else:
            lam = (other.y() - self.y()) / (other.x() - self.x())
            rem = other.x() - self.x()

        check = self.check_lam(lam, rem)
        if check:
            return check
        mu = self.mu(lam)
        x = lam ** 2 - self.x() - other.x()
        y = lam * x + mu
        return self.return_new(x, -y)


    def __sub__(self, other):
        return self + (-other)


    def __pow__(self, other):
        if type(self) == type(other):
            return self + other
        if not isinstance(other, int):
            raise TypeError
        out = Identity()
        for _ in range(other):
            out += self
        return out
        lam = self.lambda_same()
        mu = self.mu(lam)
        x = lam ** 2 - (other * self.x())
        y = lam * x + mu
        return self.return_new(x, -y)


    def __mul__(self, other):
        if isinstance(other, int):
            return self.x() * other
        return self + other


    #__mul__ = __add__
    __rmul__ = __mul__
    __rpow__ = __pow__

    def __mod__(self, other):
        return self


    def __eq__(self, other):
        if type(other) != type(self):
            return False
        return self.x() == other.x() and self.y() == other.y()


    def __str__(self):
        return str("(" + str(self.x()) + "," + str(self.y()) + ")")


    def __int__(self):
        return int(self.x())


    def float(self):
        return float(self.x()), float(self.y())


    def __neg__(self):
        return self.return_new(self.x(), -self.y())


    def comp_b(self, b):
        return self.b() == b


    def ret_curve(self):
        b = self.b()
        return "y^2 = x^3 + " + str(self.a) + "x + " + str(b)


    def _is_torsion(self):
        if not (self.x().is_integer() and self.y().is_integer()):
            return False
        if self.y() == 0:
            return True
        div = float(self.der() / self.y() ** 2)
        if div == int(div):
            return True
        return False


    def is_torsion(self):
        check = self
        i = 1
        while check != Identity():
            if not check._is_torsion():
                return False
            check += self
            i += 1
        return i


    def return_new(self, x, y):
        return Point(x, y, self.a)



class QPoint(Point):

    def __init__(self, x=0, y=0, a=0):
        if isinstance(x, (int, float)):
            x = Rational(x, 1)
        if isinstance(y, (int, float)):
            y = Rational(y, 1)
        if not (isinstance(x, Rational) or isinstance(
                y, Rational)) and x is not None:
            raise TypeError

        super().__init__(x, y, a)


    def return_new(self, x, y):
        return QPoint(x, y, self.a)



class FPoint(Point):

    def __init__(self, x=0, y=0, a=0, p=7):
        if isinstance(x, int):
            x = Modulo(x, p)
        if isinstance(y, int):
            y = Modulo(y, p)
        if not (isinstance(x, Modulo) or isinstance(
                y, Modulo)) and x is not None:
            raise TypeError
        self.p = p

        super().__init__(x, y, a)


    def return_new(self, x, y):
        return FPoint(x, y, self.a, self.p)


    def check_lam(self, lam, rem):
        if not lam:
            return gcd(rem.num, self.p)
        return False


    def _is_torsion(self, *_):
        return True


    def __str__(self):
        return str("(" + str(int(self.x())) + "," + str(self.y()) + ")")


    def comp_b(self, b):
        return self.b() == b % self.p



class Identity(Point):

    def __init__(self, *_, a=0):
        super().__init__(None, None, a)


    def __add__(self, other):
        return other


    __radd__ = __add__
    __sub__ = __add__
    __rsub__ = __add__
    __mul__ = __add__
    __rmul__ = __mul__

    def __pow_(self, other):
        return self


    def __eq__(self, other):
        if isinstance(other, Identity):
            return True
        return False


    def __str__(self):
        return "O"


    def float(self):
        return str(self)


    def __neg__(self):
        return self


    def ret_curve(self):
        return str(self)



def curve_template(point, **kwargs):
    return lambda x, y: point(x, y, **kwargs)


def curve_define(point, a, b, **kwargs):
    if point == "f":
        point = FPoint
    elif point == "q":
        point = QPoint
    elif isinstance(point, str):
        point = Point

    def make_point(x, y):
        p = point(x, y, a, **kwargs)
        if not p.comp_b(b):
            print("Invalid point")
            return None
        return p
    return make_point


def check_point(x, a, b, p):
    sqr = x ** 3 + a * x + b
    sqr = Modulo(sqr, p)
    if q_residue(sqr, p):
        return sqr.sqrt()
    return False


def gen_all_points(a, b, p):
    out = []
    curve = curve_define("f", a, b, p=p)
    for i in range(p):
        y = check_point(i, a, b, p)
        if y:
            out.append(curve(i, y))
            out.append(curve(i, -y))
    return out


def compute_points(q, a, b):
    return None


def main():
    p = QPoint(-1, 4, 0)
    q = QPoint(2, 5, 0)
    i = Identity()

    t = QPoint(2, 3, 0)
    t2 = QPoint(-1, 0, 0)
    print(t.is_torsion())

    n = QPoint(0, 1, -1)
    print(n.is_torsion())

    p = FPoint(2, 3, 1, p=7)
    q = FPoint(4, 2, 1, p=7)
    print(p + q)
    p += q

    print(p % 1)


def test_torsion():
    p = FPoint(0, 3, 2, 7)
    print(p.is_torsion())
    print(p ** 8)


if __name__ == "__main__":
    #main()
    test_torsion()
