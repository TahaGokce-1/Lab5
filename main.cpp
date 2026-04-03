#include <iostream>
using namespace std;

double power(double r, int n) {
    if (n == 0) return 1;
    return r * power(r, n - 1);
}

double geometric_recursive(int n, double r) {
    if (n == 0) return 1;
    return power(r, n) + geometric_recursive(n - 1, r);
}

int main() {
    int n;
    double r;

    cout << "Enter r for geometric series: ";
    cin >> r;
    cout << "Enter n (number of terms) for geometric series: ";
    cin >> n;

    double result = geometric_recursive(n, r);

    cout << "Geometric series result: " << result << endl;

    return 0;
}