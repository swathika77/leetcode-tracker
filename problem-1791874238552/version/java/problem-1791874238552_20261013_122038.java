// Last updated: 13/10/2026, 12:20:38
1import java.util.*;
2
3class Solution {
4    public List<Integer> maxPrimes(int n, int s) {
5        // Step 1: Generate all primes ≤ n using Sieve of Eratosthenes
6        List<Integer> primes = new ArrayList<>();
7        boolean[] isPrime = new boolean[n + 1];
8        Arrays.fill(isPrime, true);
9        if (n >= 0) isPrime[0] = false;
10        if (n >= 1) isPrime[1] = false;
11        
12        for (int i = 2; i <= n; i++) {
13            if (isPrime[i]) {
14                primes.add(i);
15                for (long j = (long)i * i; j <= n; j += i) {
16                    isPrime[(int)j] = false;
17                }
18            }
19        }
20        
21        // Step 2: Select primes greedily from smallest to largest
22        List<Integer> result = new ArrayList<>();
23        int sum = 0;
24        for (int p : primes) {
25            if (sum + p <= s) {
26                result.add(p);
27                sum += p;
28            } else {
29                break; // can't add more without exceeding s
30            }
31        }
32        
33        return result;
34    }
35}
36