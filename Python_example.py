import threading
import math

def adder(vals):
    ret_val = sum(vals)
    with lock:
        result.append(ret_val)
    
def cumsum(vals):
    ret_vals = [vals[0]]
    for x in range(1, len(vals)):
        ret_vals.append(ret_vals[x-1] + vals[x])
    return ret_vals



threads = []
vals = range(1,100001)
num_threads = 8
print(num_threads)
chunk_length = num_threads * [math.floor(len(vals)/num_threads)]
for x in range(0,(len(vals) % num_threads)):
    chunk_length[x]= chunk_length[x]+1
chunk_index = [0]
for x in cumsum(chunk_length):
    chunk_index.append(x)
chunks = []

result = []
lock = threading.Lock()

for x in range(1, len(chunk_index)):
    chunks.append(vals[chunk_index[x-1]:chunk_index[x]:1])

for chunk in chunks:
    t = threading.Thread(target=adder, args=[chunk])
    threads.append(t)

for t in threads:
    t.start()

for t in threads:
    t.join()

print(len(vals))
print(sum(result))
print(sum(vals))

#https://docs.python.org/3/library/threading.html#