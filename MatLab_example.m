function ret = threaded_summation(vals)
    ret = sum(vals);
end

delete(gcp('nocreate'));
% Clears previous configurations so it can be run again
vals = 1:100000;
num_threads = 6; % Limited by default to the number of physical cores on your cpu
dims = floor(length(vals)/num_threads) * ones(1,num_threads);
correction = mod(length(vals),num_threads);
for x = 1:correction
    dims(x) = dims(x) + 1;
end
chunks = mat2cell(vals, 1, dims);
threaded_results = zeros(1,num_threads);
parpool("threads", 6);
parfor i=1:num_threads
    % call the function
    threaded_results(i) = threaded_summation(chunks{i});
end


fprintf("%d\n", sum(vals));
fprintf("%d\n",sum(threaded_results));

%matlabpool open 
%
%% https://stackoverflow.com/questions/4495000/multi-threading-in-matlab