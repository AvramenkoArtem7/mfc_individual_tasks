# Task 3.4

# ЗАСОБИ ШІ ВИКОРИСТОВУВАЛИСЬ ДЛЯ ПЕРЕВІРКИ АЛГОРИТМІЧНОЇ ТА МАТЕМАТИЧНОЇ ЛОГІКИ КОДУ, РОЗ'ЯСНЕННЯ СИНТАКСИСУ numpy


import numpy as np
import random

def babai_rounding(B, t):
    # реалізація формули з завдання : v = ⌊𝑡 · B^−1⌉ · B
    B_q = B.astype(np.float64) # переведення в дійсні значення
    inv = np.linalg.inv(B_q)
    coefs = np.dot(t, inv)
    rounded = np.round(coefs)   
    cv = np.dot(rounded, B_q).astype(np.int64)

    return cv


# НАСТУПНА ЧАСТИНА КОДУ (r_ij, swap, unimodular_generation) БУЛА ВЗЯТА З ПЕЙПЕРА, ТЕКСТ ЯКОГО У ФАЙЛІ unimodular_matrix_paper.pdf 
def r_ij(m, row_i, row_j, r):
    return m[row_i] + r*m[row_j]

def swap(m, row_i, row_j):
    m[row_i] = m[row_i] + m[row_j]
    m[row_j] = m[row_i] - m[row_j]
    m[row_i] = m[row_i] - m[row_j]

def unimodular_generation(n):
    a = np.eye(n, dtype=int)
    for i in range(n):
        for j in range(i+1,n):
            a[i,j] = random.randint(0,9)

    for j in range(n-1,-1,-1):
        for i in range(j+1,n):
            a[i] = r_ij(a, i, j, random.randint(2,5))
    if random.random() < 0.5:
        swap(a, 0, random.randint(1,n-1))
    return a


def main():

    # генеруємо базисну повнорангову матрицю R (діанальна матриця з 100 + матриця шуму з значеннями [-2, 2])
    R = 100 * np.eye(10, dtype=int) + np.random.randint(-2, 3, size=(10, 10))

    # генеруємо випадковий цілочисельний вектор
    m = np.random.randint(-100, 101, size=10)

    # знаходимо точку решітки за цим вектором
    c = np.dot(m, R)

    # генеруємо вектор похибки зі значеннями [-10, 10]
    e = np.random.uniform(-10, 10, size=10)

    # знаходимо target вектор
    t = c + e

    # обраховуємо найближчу точку решітки округленням Бабая за хорошим базисом (має = с)
    cv = babai_rounding(R, t)

    # генеруємо випадкову унімодулярну матрицю
    U = unimodular_generation(10)

    # за нею обраховуємо інший, поганий базис як U * R
    R_bad = np.dot(U, R)

    # обраховуємо найближчу точку решітки округленням Бабая за отрманим поганим базисом (ймовірно не с)
    cv_bad = babai_rounding(R_bad, t)
    print()
    print(f'lattice vector c : {c}')
    print()
    print(f'closest vector with good basis R : {cv}')
    print()
    print(f'closest vector with bad basis R_bad : {cv_bad}')
    print()
    print(f'error vector cv_bad - c : {cv_bad - c}')
    print()
    print(f'distance cv_bad to c ', np.linalg.norm(cv_bad - c))

    # Якість результату отриманого алгоритмом округлення Бабая залежна від коефіцієнту Адамара, відповідно обернено залежна від дефекту
    # ортогональності певного базису. Алгоритм розраховує отримати на вході базис, близький до ортогонального (фундаментальна область 
    # подібна до n-вимірного куба) і в такому разі повертає хороший результат, і абсолютно навпаки з дуже неортогональними базисами.
    # В нашому випадку, маючи хороший, майже ортогональний базис R (майже діагональна повнорангова матриця) ми отримали справжній
    # найближчий вектор (той, до якого додавали вектор похибки), проте перейшовши до іншого, гіршого базису (перемноживши R і 
    # випадкову унімодулярну матрицю U) отримали набагато гірший результат зі значною похибкою.


if __name__ == '__main__':
    main()