class Lab5:

    def factorial(self, x):

        if x == 0 or x == 1:
            return 1
        return x * self.factorial(x - 1)


    def exp_x(self, x, n):

        abs_val = lambda term: term if term >= 0 else -term

        total = 0
        for i in range(n):
            numerator = x ** (2 * i)
            denominator = self.factorial(2 * i)
            term = numerator / denominator

            if i % 2 == 1:
                term = -term

            abs_val(term)
            total += term

        return total

G_sum = 0

class Geometric:
    def geometric_recursive(self, n, r, i=0):

        global G_sum
        if i > n:
            return
        G_sum += r ** i
        self.geometric_recursive(n, r, i + 1)

if __name__ == "__main__":
    lab = Lab5()

    x_fact = int(input("Enter x for factorial: "))
    print("Factorial of x:", lab.factorial(x_fact))

    x_exp = float(input("Enter x for exp_x: "))
    n_exp = int(input("Enter n (number of terms) for exp_x: "))
    print("Result of exp_x:", lab.exp_x(x_exp, n_exp))

    geo = Geometric()
    r_geo = float(input("Enter r for geometric series: "))
    n_geo = int(input("Enter n (number of terms) for geometric series: "))
    geo.geometric_recursive(n_geo, r_geo)
    print("Geometric series result:", G_sum)