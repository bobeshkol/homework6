import math
class Rational:
    def __init__(self, n, d=1):
        if type(n) == str:
            parts = n.split('/')
            self.n = int(parts[0])
            self.d = int(parts[1])
        else:
            self.n = n
            self.d = d
        self.reduce()

    def reduce(self):
        g = math.gcd(self.n, self.d)
        self.n = self.n // g
        self.d = self.d // g

    def __add__(self, other):
        if type(other) == int:
            other = Rational(other)
        new_n = self.n * other.d + other.n * self.d
        new_d = self.d * other.d
        return Rational(new_n, new_d)

    def __str__(self):
        return str(self.n) + "/" + str(self.d)
    
class RationalList:
    def __init__(self):
        self.data = []

    def append(self, value):
        if type(value) == int:
            value = Rational(value)
        if type(value) != Rational:
            print("Помилка: не Rational")
            return
        self.data.append(value)

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        if type(value) == int:
            value = Rational(value)
        self.data[index] = value

    def __len__(self):
        return len(self.data)

    def __add__(self, other):
        new_list = RationalList()
        for x in self.data:
            new_list.append(x)
        if type(other) == RationalList:
            for x in other.data:
                new_list.append(x)
        else:
            new_list.append(other)
        return new_list

    def __iadd__(self, other):
        if type(other) == RationalList:
            for x in other.data:
                self.append(x)
        else:
            self.append(other)
        return self

    def sum(self):
        s = Rational(0)
        for x in self.data:
            s = s + x
        return s
      
    def __iter__(self):
        temp = []

        for x in self.data:
            temp.append(x)

        for i in range(len(temp)):
            for j in range(i + 1, len(temp)):
                if temp[i].d < temp[j].d:
                    t = temp[i]
                    temp[i] = temp[j]
                    temp[j] = t

        return iter(temp)
def read_file(filename):
    rlist = RationalList()
    with open(filename, 'r') as f:
        for line in f:
            parts = line.split()
            for p in parts:
                if '/' in p:
                    rlist.append(Rational(p))
                else:
                    rlist.append(int(p))
        return rlist
rlist = read_file("input03.txt")
#print(len(rlist))
#print(rlist.sum())
print("Послідовність:")
for x in rlist:
    print(x, end=" ")
print()
print(rlist.sum())