# TASK 3.5


#                                             LERNINNG WITH ERRORS
#   Один із найвідоміших примітивів постквантової криптографії побудований да задачі навчання з помилками (далі lwe).
#   Задача lwe може бути описана наступним чином : нехай в нас є деяка система діафантових рівнянь з m рівнянь та n змінними,
#   розв'язком якої є набір чисел s1, s2, ... , sn (який може бути представлений як вектор s, тоді коефіцієнти цих рівнянь
#   можна представити як деяку матрицю A розміром m x n) та набір правих частин всіх рівнянь (добуток A та s, вектор b) 
#   b1, b2, ... , bm. Якщо матриця А та b відомі, досить легко встановлюється значення s (метод Гаусса, тощо), проте ситуація
#   абсолютно змінюється якщо до всіх bi додається певна відповідна похибка ei (вектор e, координати якого дуже наближені до 0), а також 
#   значення з A та b беруться за деяким модулем q. В такому разі відновити початкове значення s майже неможливо (навіть в квантових обчисленнях),
#   оскільки задача пошуку такого s фактично зводиться до задачі пошуку найближчого вектора (CVP) : відома матриця базисних векторів A та деякий
#   вектор b', потрібно знайти найближчий до нього вектор (As = b), що стає вкрай складною задачею для сотень і тисяч вимірів решітки.
#   Для використання примітиву на практиці, формуємо публічний ключ (A, b + e = b') та приватний ключ (s). Для того щоб передати 1 біт
#   інформації таким чином беремо довільний набір рівнянь системи (рядки в A та відповідні координати b'), додаємо за модулем q та 
#   отримані результати записуємо в вектори u <- сума по a, v <- сума по b'. До v додаємо 0, якщо біт кодує 0 та floor(q / 2) якщо 
#   біт кодує 1. Маючи приватний ключ s та вектор u можемо знайти відповідне значення з b (все за модулем q), а віднявши від v отримане 
#   значення з b, отримаємо число в якому змішані деякі значкння похибок з e та додане в кінці значення. Значення переданого біту 
#   залежить від того, до якого з доданих значень (0 або floot(q / 2)) ближче знаходиться це число : до 0 - 0, до "половини" q - 1.
#   Саме для досягнення найбільшої однозначності кінцевого результату використовуються значення 0 та q/2, оскільки за модулем q
#   різниця цих чисел найбільша, а також відносно малі значення ei. Приклад реалізації алгоритму генерації ключів, шифрування та розшифрування
#   наведено нижче.
#  
#  





import numpy as np


def key_gen(n, m, q, ed):
    #generating secret key-vector
    s_vector = np.random.randint(0, q, size=n)

    #generating matrix for public key
    A_matrix = np.random.randint(0, q, size=(m, n))

    #generating error-vector
    e_vector = np.random.randint(ed[0], ed[1], size=m)

    #substitute key vector values to matrix-based SLE, adding error-vector by mod q
    b_vector = (np.dot(A_matrix, s_vector) + e_vector) % q
    
    public_key = (A_matrix, b_vector)
    
    return public_key, s_vector

def lwe_encryption(key, bit_key, q):
    A = key[0]
    b = key[1]
    
    #generating the mask for taking coeficients from specific equations
    mask = np.random.randint(0, 2, size=len(A))

    #sum up all coeficients in one equation by mod q
    u = (np.dot(A.T, mask) % q)
    
    #calculating the shift in terms of 1-bit massage
    shift = bit_key * (q // 2)

    #calculating the sum of right parts of chosen equation and adding the shift for decrypting by mod q
    v = (np.dot(b, mask) + shift) % q

    return (u, v)

def lwe_decryption(secret_key, enc_m, q):

    u = enc_m[0]
    v = enc_m[1]
    #calculating the shift, added while encrypting
    shift = (v - np.dot(u, secret_key)) % q

    #calculating the distance from shift to 0 and floor(q / 2) determine the value of bit
    d_to_zero = min(shift, q - shift)
    d_to_mid = np.abs(q//2 - shift)
    
    #value closer to 0 => encrypted massage is 0, else 1
    if d_to_zero < d_to_mid :
        return 0
    else:
        return 1


def main():
    q = 97

    a, b = key_gen(n=4, m=5, q=q, ed=(-3, 3))
    enc = lwe_encryption(key=a, bit_key=1, q=q)
    dec = lwe_decryption(secret_key=b, enc_m=enc, q=q)
    print(b)
    print(dec)


if __name__ == "__main__":
    main()