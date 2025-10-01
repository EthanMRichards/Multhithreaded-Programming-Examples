#include <thread>
#include <mutex>
#include <cstdlib>
#include <cstdio>
#include <vector>

long long int threaded_rets[8];

long long int summation(int vals[], int len){
    long long int sum = 0;
    for(int x = 0; x < len; x++){
        sum += (long)vals[x];
    }
    return sum;
}

int* cumsum(int vals[], int len) {
    int* ret = (int*)calloc(len+1, sizeof(int));
    ret[0] = 0;
    ret[1] = vals[0];
    for(int x = 2; x < len+1; x ++){
        ret[x] = ret[x-1] + vals[x-1];
    }
    return ret;
}

void threaded_sums(int vals[], int len, int idx){
    threaded_rets[idx] = summation(vals, len);
    free(vals);
}

int main(int argc, char** argv){
    const int len = 100000;
    int* vals = (int*)calloc(len, sizeof(int));
    for(int x = 1; x <= len; x++){
        vals[x-1] = x;
    }

    const int num_threads = 8;
    int* chunk_lens = (int*)calloc(num_threads, sizeof(int));
    int chunk_len = len / num_threads;
    int corrections = len % num_threads;
    for(int x = 0; x < num_threads; x++){
        chunk_lens[x] = chunk_len + ((x < corrections) ? 1 : 0);
    }

    int**chunks = (int**)calloc(num_threads, sizeof(int*));
    for (int x = 0; x < num_threads; x++){
        chunks[x] = (int*)calloc(chunk_lens[x], sizeof(int*));
    }

    int* iter_chunks = cumsum(chunk_lens, num_threads);
    int idx = 0;
    for (int x = 0; x < num_threads+1; x++){
        printf("%d, ", iter_chunks[x]);
    }
    printf("\n");

    for (int x = 0; x < num_threads; x++){
        for (int y = iter_chunks[x]; y < iter_chunks[x+1]; y++){
            chunks[x][idx++] = vals[y];
        }
        idx = 0;
    }
    std::thread threads[num_threads];
    for (int x = 0; x < num_threads; x++){
        threads[x] = std::thread(threaded_sums, chunks[x], chunk_lens[x], x);
    }
    for (int x = 0; x < num_threads; x++){
        threads[x].join();
    }
    long long int threaded_sum = 0;
    for (int x = 0; x < num_threads; x++){
        threaded_sum += threaded_rets[x];
    }
    printf("%lld\n",threaded_sum);
    printf("%lld\n",summation(vals, (int)len));


    //frees
    free(chunks);
    free(iter_chunks);
    free(chunk_lens);
    free(vals);
    free(threaded_rets);
    return EXIT_SUCCESS;
}

// https://www.geeksforgeeks.org/cpp/multithreading-in-cpp/
// https://www.geeksforgeeks.org/cpp/std-mutex-in-cpp/