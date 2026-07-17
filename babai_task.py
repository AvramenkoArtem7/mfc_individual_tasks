import numpy as np
from fpylll import LLL, IntegerMatrix

# ЗАСОБИ ШІ ВИКОРИСТОВУВАЛИСЬ ДЛЯ ПЕРЕВІРКИ АЛГОРИТМІЧНОЇ ТА МАТЕМАТИЧНОЇ ЛОГІКИ КОДУ

def babai_rounding(matrix, target):    # реалізація округлення бабая
    
    matrix_np = np.array([list(r) for r in matrix])
    coefs = np.linalg.solve(matrix_np.T, target)
    rounded = np.round(coefs)
    cv = np.dot(matrix_np.T, rounded)
    
    return cv


def main():

    B = IntegerMatrix(3, 3)
    t = np.array([1000, 500, 200])

    # B9 basis matrix
    B[0,0] = 99; B[0,1] = 100; B[0,2] = 101
    B[1,0] = 100; B[1,1] = 102; B[1,2] = 104
    B[2,0] = 101; B[2,1] = 104; B[2,2] = 108
    
    # запускаємо алгоритм Бабая для базису ДО LLL-редукції
    bb_origin = babai_rounding(B, t)

    # LLL-редукуємо базис та знову запускаємо округлення Бабая
    LLL.reduction(B, delta=0.75)
    print(f"shortest vector after reduction : {B[0].norm()}")
    bb_reducted = babai_rounding(B, t)

    # обраховуємо відстані до різницю (відстань) вектора t та векторів після округлення
    dist = np.linalg.norm(bb_origin - t)
    dist_lll = np.linalg.norm(bb_reducted - t)
    
    print(f"distance to t without LLL : {dist}") # 121.25180411028943 відстань після округлення з нередукованим базисом

    print(f"distance to t with LLL : {dist_lll}") # 13.416407864998739 відстань після округлення з LLL-редукованим базисом




if __name__ == "__main__":
    main()