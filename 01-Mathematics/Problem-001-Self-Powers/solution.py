
MOD = 10**10
total = 0

for n in range(1, 1001):
    total = (total + pow(n, n, MOD)) % MOD

print(f"{total:010d}")

   