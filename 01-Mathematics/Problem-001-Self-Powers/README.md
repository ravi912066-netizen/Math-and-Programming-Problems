# Problem 001 - Self Powers

## Problem
Find the last ten digits of the series:

1¹ + 2² + 3³ + ... + 1000¹⁰⁰⁰

## Concept
- Modular Arithmetic
- Exponentiation
- Number Theory

## Approach
1. Calculate each number raised to its own power.
2. Use modulo 10^10 to keep only the last ten digits.
3. Add each result to the total.
4. Apply modulo after every addition.

## Python Solution
See `solution.py`.

## Output
`9110846700`

## Time Complexity
O(N log N) using modular exponentiation.

## Space Complexity
O(1)