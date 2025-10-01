import threading
import math

def adder(vals):
    ret_val = sum(vals)
    with lock:
        result.append(ret_val)
        ## Waits for lock to be released (if another thread holds it) before appending ret val to the result global variable
    
def cumsum(vals):
    ret_vals = [vals[0]]
    for x in range(1, len(vals)):
        ret_vals.append(ret_vals[x-1] + vals[x])
    return ret_vals
    ## returns an array of the sums of values up to and including that index
    ## [1, 1+2, 1+2+3, ...]
    ## Numpy library includes a cumulative summation function but I just didn't feel like fighting with the 
    ## virtual codespace to get that to work

threads = []
vals = range(1,100001)  ## returns an array of 1 to 1000000
num_threads = 8

chunk_length = num_threads * [math.floor(len(vals)/num_threads)]
## creates an array the length of num_threads, with an evenly distributed number of tasks

for x in range(0,(len(vals) % num_threads)):
    chunk_length[x]= chunk_length[x]+1
## Assuming that the length of vals could be something other than a multiple of the number of threads
## we need a correction on the first few chunks to include every index as we are initially rounding down


chunk_index = [0]
for x in cumsum(chunk_length):
    chunk_index.append(x)
## This loop gets an array with the start and stop indexes of vals for every chunk

chunks = []

result = []
lock = threading.Lock()

for x in range(1, len(chunk_index)):
    chunks.append(vals[chunk_index[x-1]:chunk_index[x]:1])
## This loop assigns all the previously determined values to each chunk 

for chunk in chunks:
    t = threading.Thread(target=adder, args=[chunk])
    threads.append(t)
## This initializes a thread for each chunk and appends it to an array

for t in threads:
    t.start()

for t in threads:
    t.join()
## By joining them, the executer will wait here until all threads are done before continuing

print(len(vals))
print(sum(result))
print(sum(vals))

## Robert reccommended the threadpool library as well, which could be another fantastic alternative to threading used here

#https://docs.python.org/3/library/threading.html#