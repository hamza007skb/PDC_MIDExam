_________________________________________________________________________________________________________________________________________________________
Table comparing Sequential, Parallel, Distributed

| Method                     | Execution Time (s) | Speedup (vs Sequential) |
| -------------------------- | ------------------ | ----------------------- |
| Sequential                 | 0.08               | 1.00x                   |
| Parallel (Best: 8 Workers) | 0.029              | 2.76x                   |
| Distributed (2 Nodes)      | 0.26               | 0.31x                   |

_________________________________________________________________________________________________________________________________________________________
Best number of workers (explain why)

| Workers | Time (s) | Speedup |
| ------- | -------- | ------- |
|   1     | 0.120    | 1.00x   |
|   2     | 0.044    | 2.71x   | 
|   4     | 0.031    | 3.84x   | 
|   8     | 0.029    | 4.11x   | 
|   16    | 0.029    | 4.08x   | 
Best Number of Workers = 8
The fastest parallel result occurs at 8 threads with a time of 0.029 seconds.
Performance improves from 1 → 2 → 4 → 8 threads, but plateaus at 16 threads because the workload becomes too small relative to thread overhead. The CPU is already fully utilized at 8 worker threads, so increasing threads further only adds scheduling cost without speeding up image processing.
Conclusion:
8 threads is the optimal choice for this dataset and system.

_________________________________________________________________________________________________________________________________________________________
How parallelism improved performance and what bottlenecks still exist?
Parallelism helped by letting multiple workers handle images at the same time, reducing the total time needed to finish the task. When we increased the number of workers, the speed improved a lot at first. However, after a certain point, adding more workers didn’t help much because they started waiting on each other and sharing the same computer resources. In the distributed system, the communication and setup between machines caused extra delay, so even though the work was shared, it did not become faster overall.
_________________________________________________________________________________________________________________________________________________________
