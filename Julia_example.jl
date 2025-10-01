function summation(vals)
    return sum(vals)
end

vals = range(1, 100000) ##gets an array of values from 1 to 1000000
chunks = Iterators.partition(vals, ceil(Int, length(vals) / Threads.nthreads()))
## splits tasks into equivalently sized chunks for each thread

tasks = map(chunks) do chunk
    Threads.@spawn summation(chunk)
end
## calls a thread for each chunk, each using the target function (summation() in this case)

all_chunks=fetch.(tasks)
## receives the data from each task in a single array

println(length(vals))  ## Was just for troubleshooting


println(sum(all_chunks))
## prints the final sum of all the valuations in summation;

print(sum(vals))
## all_chunks will be an array of results from the target_function on each chunk.  
## These can be appended or run one more time for a final single result or whatever

## https://docs.julialang.org/en/v1/manual/multi-threading/
