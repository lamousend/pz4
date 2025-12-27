import logging
from functools import lru_cache
import time

logging.basicConfig(level=logging.INFO, filename="py_log.log",filemode="w", format="%(asctime)s - %(levelname)s - %(message)s",
                    encoding='utf-8')


# Итеративная функция
def itr(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(2, n+1):
        a, b = b, a+b
    return b

# Рекурсивная функция
@lru_cache(maxsize=None)
def rec(n):
    if n <= 1:
        return n
    return rec(n-1)+rec(n-2)

# Рекурсивная функция подсчета суммы всех чисел в списке
def summ(c):
    k = 0
    for j in c:
        if isinstance(j, list):
            k += summ(j)
        else:
            k += j
    return k

p = 50
logging.info('запуск итеративной функции')
start = time.perf_counter()
result_itr = itr(p)
end = time.perf_counter()
raz = end - start
logging.info(f'конец итеративной функции. Вывод результата: {result_itr}')
logging.info(f'Время выполнения: {raz:.8f} сек')

logging.info('запуск рекурсивной функции')
start = time.perf_counter()
result_rec = rec(p)
end = time.perf_counter()
raz = end - start
logging.info(f'конец рекурсивной функции. Вывод результата = {result_rec}')
logging.info(f'Время выполнения: {raz:.8f} сек')

logging.info(f'Сравним результаты: {result_itr == result_rec}')



s = [1, 2, [3, 4, [5, 6]], 7, [8]]

logging.info('начало подсчета суммы')
result_sum = summ(s)
logging.info(f'конец подсчета. Вывод результата = {result_sum}')