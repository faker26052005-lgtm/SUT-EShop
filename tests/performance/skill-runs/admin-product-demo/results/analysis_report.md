# Automated JTL Performance Analysis Report

## 23120183_Load_20261124_171351.jtl
- **Duration**: `19.5s` | **HTTP Samples**: `1496` | **RPS**: `76.81 req/s`
- **HTTP Summary**: `Avg=15.6 ms` | `p95=61.2 ms` | `p99=122.1 ms` | `Max=224 ms` | `Errors=0 (0.00%)`
- **Status Codes**: `{'200': 1496}`

| Label | Samples | Err (%) | Avg (ms) | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `01 - Auth: POST /api/login` | 32 | 0 (0.00%) | 24.6 | 5.0 | 178.9 | 224.0 | 224 |
| `02 - Transactional: POST /api/categories` | 306 | 0 (0.00%) | 18.5 | 10.0 | 77.2 | 111.6 | 154 |
| `03 - Transactional: POST /api/products` | 301 | 0 (0.00%) | 17.7 | 9.0 | 62.0 | 119.0 | 152 |
| `04 - Read: GET /api/products` | 293 | 0 (0.00%) | 7.9 | 4.0 | 31.8 | 58.2 | 63 |
| `05 - Cleanup: DELETE /api/categories/:id` | 287 | 0 (0.00%) | 17.9 | 10.0 | 72.1 | 126.1 | 137 |
| `06 - Cleanup: DELETE /api/products/:id` | 277 | 0 (0.00%) | 14.7 | 8.0 | 54.2 | 131.5 | 168 |
| `E2E Admin Product Demo Workflow` | 284 | 0 (0.00%) | 74.8 | 54.5 | 195.8 | 250.9 | 344 |

## 23120183_Stress_20261124_171351.jtl
- **Duration**: `41.6s` | **HTTP Samples**: `7200` | **RPS**: `173.09 req/s`
- **HTTP Summary**: `Avg=530.2 ms` | `p95=2026.0 ms` | `p99=2852.0 ms` | `Max=2975 ms` | `Errors=416 (5.78%)`
- **Status Codes**: `{'200': 7200}`

| Label | Samples | Err (%) | Avg (ms) | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `01 - Auth: POST /api/login` | 240 | 0 (0.00%) | 699.9 | 511.5 | 1799.5 | 1964.6 | 1983 |
| `02 - Transactional: POST /api/categories` | 1480 | 72 (4.86%) | 527.7 | 56.0 | 1949.3 | 2822.3 | 2927 |
| `03 - Transactional: POST /api/products` | 1435 | 100 (6.97%) | 538.0 | 55.0 | 2044.0 | 2800.9 | 2927 |
| `04 - Read: GET /api/products` | 1395 | 74 (5.30%) | 515.8 | 55.0 | 2010.3 | 2337.1 | 2926 |
| `05 - Cleanup: DELETE /api/categories/:id` | 1368 | 105 (7.68%) | 558.6 | 57.0 | 2146.2 | 2896.0 | 2975 |
| `06 - Cleanup: DELETE /api/products/:id` | 1282 | 65 (5.07%) | 477.7 | 54.0 | 2002.8 | 2824.5 | 2956 |
| `E2E Admin Product Demo Workflow` | 1282 | 105 (8.19%) | 2056.8 | 252.5 | 8068.6 | 10338.6 | 10903 |

**Top Failure Reasons:**
- `105x` `E2E Admin Product Demo Workflow` (code=``): 
- `4x` `05 - Cleanup: DELETE /api/categories/:id` (code=`200`): The operation lasted too long: It took 2,876 milliseconds, but should not have lasted longer than 2,000 milliseconds.
- `2x` `03 - Transactional: POST /api/products` (code=`200`): The operation lasted too long: It took 2,103 milliseconds, but should not have lasted longer than 2,000 milliseconds.
- `2x` `05 - Cleanup: DELETE /api/categories/:id` (code=`200`): The operation lasted too long: It took 2,072 milliseconds, but should not have lasted longer than 2,000 milliseconds.
- `2x` `03 - Transactional: POST /api/products` (code=`200`): The operation lasted too long: It took 2,052 milliseconds, but should not have lasted longer than 2,000 milliseconds.

## 23120183_Spike_20261124_171351.jtl
- **Duration**: `29.4s` | **HTTP Samples**: `1930` | **RPS**: `65.74 req/s`
- **HTTP Summary**: `Avg=1338.4 ms` | `p95=3594.0 ms` | `p99=3623.0 ms` | `Max=4380 ms` | `Errors=746 (38.65%)`
- **Status Codes**: `{'200': 1930}`

| Label | Samples | Err (%) | Avg (ms) | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `01 - Auth: POST /api/login` | 240 | 57 (23.75%) | 1091.5 | 884.5 | 2248.1 | 2292.4 | 2341 |
| `02 - Transactional: POST /api/categories` | 414 | 117 (28.26%) | 1351.8 | 797.0 | 3609.0 | 3639.9 | 4380 |
| `03 - Transactional: POST /api/products` | 392 | 180 (45.92%) | 1496.4 | 1709.5 | 3607.4 | 3623.0 | 3635 |
| `04 - Read: GET /api/products` | 384 | 193 (50.26%) | 1498.7 | 2104.0 | 3370.4 | 3598.0 | 3637 |
| `05 - Cleanup: DELETE /api/categories/:id` | 294 | 139 (47.28%) | 1453.1 | 628.0 | 3581.3 | 3620.3 | 3785 |
| `06 - Cleanup: DELETE /api/products/:id` | 206 | 60 (29.13%) | 835.6 | 32.5 | 2945.0 | 3557.8 | 3734 |
| `E2E Admin Product Demo Workflow` | 208 | 72 (34.62%) | 3208.9 | 225.5 | 11531.5 | 11621.9 | 11672 |

**Top Failure Reasons:**
- `72x` `E2E Admin Product Demo Workflow` (code=``): 
- `10x` `05 - Cleanup: DELETE /api/categories/:id` (code=`200`): The operation lasted too long: It took 2,845 milliseconds, but should not have lasted longer than 2,000 milliseconds.
- `7x` `04 - Read: GET /api/products` (code=`200`): The operation lasted too long: It took 2,126 milliseconds, but should not have lasted longer than 2,000 milliseconds.
- `7x` `05 - Cleanup: DELETE /api/categories/:id` (code=`200`): The operation lasted too long: It took 2,846 milliseconds, but should not have lasted longer than 2,000 milliseconds.
- `7x` `04 - Read: GET /api/products` (code=`200`): The operation lasted too long: It took 2,839 milliseconds, but should not have lasted longer than 2,000 milliseconds.

## 23120183_Endurance_20261124_171351.jtl
- **Duration**: `29.7s` | **HTTP Samples**: `7569` | **RPS**: `255.27 req/s`
- **HTTP Summary**: `Avg=163.5 ms` | `p95=263.0 ms` | `p99=731.6 ms` | `Max=862 ms` | `Errors=0 (0.00%)`
- **Status Codes**: `{'200': 7569}`

| Label | Samples | Err (%) | Avg (ms) | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `01 - Auth: POST /api/login` | 128 | 0 (0.00%) | 71.2 | 20.0 | 297.7 | 402.7 | 433 |
| `02 - Transactional: POST /api/categories` | 1538 | 0 (0.00%) | 162.5 | 159.0 | 262.1 | 722.9 | 858 |
| `03 - Transactional: POST /api/products` | 1518 | 0 (0.00%) | 166.0 | 159.0 | 271.0 | 774.8 | 855 |
| `04 - Read: GET /api/products` | 1493 | 0 (0.00%) | 168.9 | 161.0 | 271.4 | 758.7 | 862 |
| `05 - Cleanup: DELETE /api/categories/:id` | 1462 | 0 (0.00%) | 162.9 | 158.0 | 258.0 | 692.0 | 848 |
| `06 - Cleanup: DELETE /api/products/:id` | 1430 | 0 (0.00%) | 165.3 | 160.0 | 255.0 | 629.2 | 859 |
| `E2E Admin Product Demo Workflow` | 1447 | 0 (0.00%) | 837.5 | 814.0 | 1509.0 | 1741.6 | 1898 |
