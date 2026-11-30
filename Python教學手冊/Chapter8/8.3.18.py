import ex8_18_m2 as M2
import time

start = time.perf_counter()

lst = []
for i in range(1, 10000):

    if(M2.is_armstrong(i)):
        lst.append(i)
print(lst)

end = time.perf_counter()

print(start)
print(end)
print(f"運行時間：{(end - start):.6f}秒")