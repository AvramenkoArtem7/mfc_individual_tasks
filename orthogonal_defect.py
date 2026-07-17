# TASK 3.7 

import numpy as np
from fpylll import LLL, IntegerMatrix



def get_orthogonal_defect(matrix):
    det = abs(np.linalg.det(matrix))
    norm_prod = 1
    
    for i in range(matrix.shape[1]):
        v = matrix[i, :]
        v_norm = np.linalg.norm(v)
        norm_prod *= v_norm
       
    defect = norm_prod / det
    return defect



def main():
    
# ШІ ВИКОРИСТОВУВАВСЯ ДЛЯ ПОЯСНЕННЯ ДЕЯКИХ ІНСТРУМЕНТІВ numpy ТА fpylll, А ТАКОЖ ДЛЯ ФІНАЛЬНОЇ ПЕРЕВІРКИ ЛОГІКИ ДАНОЇ РЕАЛІЗАЦІЇ.


    B = np.random.randint(-(2**10), 2**10, size=(15, 15))
    short = np.min(np.linalg.norm(B, axis=1))
    defect1 = get_orthogonal_defect(B)
    print("-" * 70)
    print(f"the shortest vector : {short}")
    print(f"the orthogonal defect : {defect1}")

    print("-" * 70)
    B_int_matrix = IntegerMatrix.from_matrix(B)
    B_reduced = LLL.reduction(B_int_matrix)
    short_lll = np.linalg.norm(B_reduced[0])
    B_reduced_np = np.array([list(r) for r in B_reduced])
    defect2 = get_orthogonal_defect(B_reduced_np)
    print(f"the shortest vector after LLL reduction : {short_lll} ")
    print(f"the orthogonal defect after LLL : {defect2}")
 
   

if __name__ == "__main__":
    main()