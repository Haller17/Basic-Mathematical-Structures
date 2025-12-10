# Discrete Structures (CSCI 220)
# July 2024
# Assignment 3 - Basic Mathematical Structures
# Andrew Haller

# Acknowledgements:
# I used the following sites ... #https://stackoverflow.com/questions/1482308/how-to-get-all-subsets-of-a-set-powerset

from itertools import chain, combinations
import Assignment01 as as1
from random import randint
import numpy as np


#[1] Define a function get_function_type(func, func_domain, func_co_domain) that receives a function "func" and two sets - domain and co_domain and determines whether the function passed in is "partial", "bijectve", "injective", or "surjective". First, compute func_range by evaluating the function for each value of the domain.

#If for any value in the domain, the function evaluates to something outside the co_domain, then the function is partial (and not total), and you can exit early. Otherwise,
#If the size of the domain is the same as the size of the range, and the range is the same as the co_domain, the the function is bijective.
#If the range is the same as the co_domain, then  the function is surjective.
#If the size of the range is the same as the size of the domain, then the function is injective

def analyze_func_type(func, func_domain, func_co_domain):
    is_total = True
    is_partial = True
    is_injective = True

    func_range = set()
    for n in func_domain:
        y = func(n)
        if y not in func_co_domain:
            is_total = False
        elif y in func_range:
            is_injective = False
        else:
            func_range.add(y)
    is_surjective = (func_co_domain == func_range)
    is_bijective = is_total and is_injective and is_surjective

    print("Function", func.__name__, as1.func_body(func))
    print("Total", is_total)
    print("Partial", is_partial)
    print("Bijective", is_bijective)
    print("Surjective", is_surjective)
    print("Injective", is_injective)
    print("domain", func_domain)
    print("co_domain", func_co_domain)
    print("range", func_range)
    print()


def f_identity(n):
    return n


def f_successor(n):
    return n + 1


def f_predecessor(n):
    return n - 1


def q1():
    func_domain = set([i for i in range(11)])
    func_co_domain = func_domain
    for func in [f_identity, f_successor, f_predecessor]:
        analyze_func_type(func, func_domain, func_co_domain)


#[2] Define functions that compute the following set operations.
# The first five functions are binary and should accept two arguments each,
# while the last function is unary and should accept only one argument.
# You may use built-in functions to your language or implement them yourself.

# set_union(set1, set2) : X ∪ Y
# set_intersection(set1, set2): X ∩ Y
# set_difference(set1, set2): X − Y
# set_symmetric_difference(set1, set2):  X ∆  Y
# set_cartesian_product(set1, set2): X x Y
# set_power_set(set1):  P(X)


def set_union(set1, set2):
    set3 = set()
    for i in set1:
        set3.add(i)
    for i in set2:
        if i not in set3:
            set3.add(i)
        return set3


def set_intersection(set1, set2):
    set3 = set()
    for i in set1:
        if i in set2:
            set3.add(i)
    return set3


def set_difference(set1, set2):
    set3 = set()
    for i in set1:
        if i not in set2:
            set3.add(i)
    return set3


def set_symmetric_difference(set1, set2):
    set3 = set()
    for i in set1:
        if i not in set2:
            set3.add(i)
    for i in set2:
        if i not in set1:
            set3.add(i)
    return set3


def set_cartesian_product(set1, set2):
    set3 = set()
    for i in set1:
        for j in set2:
            set3.add((i, j))
    return set3


#https://stackoverflow.com/questions/1482308/how-to-get-all-subsets-of-a-set-powerset
def set_power_set(set1):
    s = list(set1)
    junk = str(list(chain.from_iterable(combinations(s, r) for r in range(len(s) + 1))))
    return junk.replace('[', '{').replace(']', '}').replace('(', '{').replace(')', '}').replace(',}', '}')


def set_operations(set1, set2):
    print("set1", set1)
    print("set2", set2)
    print("union", set_union(set1, set2))
    print("intersection", set_intersection(set1, set2))
    print("difference", set_difference(set1, set2))
    print("symmetric_difference", set_symmetric_difference(set1, set2))
    print("cartesian_product", set_cartesian_product(set1, set2))
    print("power_set1", set_power_set(set1))
    print("power_set2", set_power_set(set2))


def q2():
    set1 = {"a", "ab", "abc", "abcd"}
    set2 = {"a", "bb", "ccc", "dddd"}
    set_operations(set1, set2)


#[3] Consider the following sums of series:

#counting(n) = 1 + 2 + … + n
#squares(n) = 1^2 + 2^2 + 3^2 + … + n^2
#cubes(n) = 1^3 + 2^3 + 3^3 + … + n^3
#geomteric_series(a, r, n) = a + ar + ar^2 + … + ar^n
#arithemetic_series(n, a, d) = a + ad + 2ad + … + nad

#[a] Write functions to compute each sum by looping over the terms
#[b] Write functions to compute each term by using a closed-form formula available in slides or online
#[c] Compare the results (since there may be roundoff error, do not look for equality but rather a difference less than 1)

def counting_series_loop(n):
    return sum([i for i in range(1, n + 1)])


def counting_series_formula(n):
    return n * (n + 1) // 2


def square_series_loop(n):
    return sum([i ** 2 for i in range(1, n + 1)])


def square_series_formula(n):
    return n * (n + 1) * (2 * n + 1) // 6


def cube_series_loop(n):
    return sum([i ** 3 for i in range(1, n + 1)])


def cube_series_formula(n):
    return (n * (n + 1) // 2) ** 2


def geometric_series_loop(n, a, r):
    return sum([a * r ** i for i in range(n + 1)])


def geometric_series_formula(n, a, r):
    return a * (r ** (n + 1) - 1) // (r - 1)


def arithmatic_series_loop(n, a, d):
    return sum([a + i * d for i in range(n + 1)])


def arithmatic_series_formula(n, a, d):
    return a * (n + 1) + (d * n * (n + 1) // 2)


def compare_sums(name, n, sum1, sum2):
    match = sum1 == sum2
    print(name, n, sum1, sum2, "Match" if match else "Not Match")


def q3():
    n = 10
    compare_sums("Counting series", n, counting_series_loop(n), counting_series_formula(n))
    compare_sums("Square series", n, square_series_loop(n), square_series_formula(n))
    compare_sums("Cube series", n, cube_series_loop(n), cube_series_formula(n))
    compare_sums("Geometric series", n, geometric_series_formula(n, 1, 2), geometric_series_loop(n, 1, 2))
    compare_sums("Arithmatic series", n, arithmatic_series_formula(n, 1, 2), arithmatic_series_loop(n, 1, 2))


# [4] Consider a pair of matrices
# [a] Code the generation of random n x n integer matrices and call it twice.
# [b] Code the sum of the matrices using loops, list comprehension,  and numpy.matrix.sum(), and compare the results
# [c] Code the product of the matrices using loops, list comprehension,  and numpy.multiply(), and compare the results.

def print_matrices(mat1, mat2):
    print(np.array_equal(mat1, mat2))


def random_matrix(n, mn, mx):
    return [[randint(mn, mx) for _ in range(n)] for _ in range(n)]


def sum_matrix_loop(mat1, mat2):
    return [[mat1[i][j] + mat2[i][j] for j in range(len(mat1))] for i in range(len(mat2))]


def sum_matrix_numpy(mat1, mat2):
    return np.add(mat1, mat2)


def mult_matrix_loop(mat1, mat2):
    n = len(mat1)
    return [[sum([mat1[i][k] + mat2[k][j] for k in range(n)]) for j in range(n)] for i in range(n)]


def mult_matrix_numpy(mat1, mat2):
    return np.matmul(mat1, mat2)


def compare_matrices(desc, mat1, mat2):
    print(desc)
    print(mat1)
    print(mat2)
    print(np.array_equal(mat1, mat2))


def q4():
    n = 2
    mn = 1
    mx = 10
    mat1 = random_matrix(n, mn, mx)
    mat2 = random_matrix(n, mn, mx)
    print(np.array(mat1))
    print(np.array(mat2))
    compare_matrices("Matrix addition", sum_matrix_loop(mat1, mat2), sum_matrix_numpy(mat1, mat2))
    compare_matrices("Matrix Multiplication", mult_matrix_loop(mat1, mat2), mult_matrix_numpy(mat1, mat2))


#[5] Define a function generate_binary_number(binary_numbers) that takes a list of the string representation of some fractional binary numbers in the range [0,1) and uses Cantor's diagonalization argument to find a number not already in that list. Be mindful of the case where there are more elements in the list than digits in each number, and assume implicit trailing zeros as needed.

#For example, for the following list,

#0.010011 # 0 x 1/2 + 1 x 1/4 + 0 x 1/8 + 0 x 1/16 + 1 x 1/32 + 1 x 1/64
#0.101010 # 1 x 1/2 + 0 x 1/4 + 1 x 1/8 + 0 x 1/16 + 1 x 1/32 + 0 x 1/64
#0.111000
#0.000111
#0.111111
#0.111000
#the generated number would be: 0.110001

def flip_bit(bit):
    return "1" if bit == "0" else "0"


def generate_binary_new_num(numbers):
    result = "0. "
    for i in range(len(numbers)):
        result += flip_bit(numbers[i][i + 2])
    return result


def q5():
    numbers = "0.010011", "0.101010", "0.111000", "0.000111", "0.111111", "0.111000"
    for number in numbers:
        print(number)
    new_number = generate_binary_new_num(numbers)
    print(generate_binary_new_num(numbers), "New")
    print(new_number in numbers)


def main():
    print("\nQuestion 1")
    q1()
    print("\nQuestion 2")
    q2()
    print("\nQuestion 3")
    q3()
    print("\nQuestion 4")
    q4()
    print("\nQuestion 5")
    q5()


# I put \n to make the program easier to read in the output.

if __name__ == '__main__':
    main()
