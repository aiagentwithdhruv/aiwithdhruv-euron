A) Function Basics 
Write a function greet(name) that returns "Hello, <name>!".
Build area_circle(r) returning area (πr²). Don’t print—return.
Create is_even(n) returning True/False.
Write max3(a,b,c) that returns the largest of three numbers without using max().
Implement count_vowels(s) returning the count of vowels in a string.
Make reverse_string(s) that returns the reversed string (no slicing).
Write sum_list(nums) to sum a list without sum().
Implement unique_chars(s) returning True if all characters are unique.
Build digit_sum(n) returning sum of digits of a non-negative integer.
Write index_of_min(nums) returning the index of the minimum element.
Implement running_total(nums) → list of cumulative sums.
Write to_title_case(s) converting sentence to title case (ignore small words: “a”, “an”, “the” unless first word).

B) Parameters, Defaults & Scope 
power(base, exp=2) returns base^exp (default square).
clip(x, low=0, high=1) returns x constrained to [low, high].
pluralize(word, count) returns “word” or “word + s” based on count; add a rule for words ending with “y”.
Implement merge_dicts(d1, d2, prefer="d2") where key conflicts are resolved by prefer.
Build count_chars(s, ignore_case=True, include_spaces=False) with those toggles.
Demonstrate shadowing: a global variable rate and compute(amount, rate=None) that uses local if provided.
Write flatten_once(nested) that flattens a list only one level deep (e.g., [1,[2,3],4] → [1,2,3,4]).
safe_div(a, b, *, default=None) returns default on division by zero.
repeat(s, times=1, sep="") repeats string with a separator.
apply_tax(price, tax=0.18, *, round_to=2) returns final price rounded.

C) Higher-Order Functions & Lambdas 
Using a lambda, sort a list of (name, score) by score descending, then name ascending.
With map, convert a list of temperatures (°C) to (°F).
With filter, keep only palindromic strings in a list.
With reduce, compute the product of numbers (no loop).
Compose two functions f and g into compose(f,g) returning a new function h(x)=f(g(x)); test with lambdas.
Write argmax(iterable, key) that returns the element with maximum key(x) (don’t use max).
Given a list of dicts {"title": str, "likes": int}, return top-k by likes using a lambda key.
Use map + lambda to strip, lowercase, and remove punctuation from a list of words.
Implement partial_sum(nums) using reduce to produce cumulative totals (functional style).
Build make_multiplier(k) that returns a function multiplying inputs by k.
Implement pipeline(funcs) that takes a list of unary functions and returns a function applying them left→right.
Given a CSV string of "name,age" lines, produce list of names of age ≥ 18 using map/filter.
Using a lambda, sort words by (length, then lexicographically).
Implement group_by(iterable, key_fn) returning a dict of key→list (don’t import itertools).
Using sorted(..., key=...), order file paths by extension, then by filename (no os.path helpers).

D) Recursion Fundamentals 
fact(n) (factorial) recursively; handle n=0.
fib(n) returning nth Fibonacci recursively; show base cases.
sum_to_n(n) returns 1+2+…+n recursively.
count_occurrences(s, ch) recursively count a char in string.
reverse_rec(s) recursively reverse a string.
is_palindrome_rec(s, i=0, j=None) recursively check palindrome.
min_rec(nums) recursively find minimum element.
binary_search_rec(nums, target, lo, hi) returning index or -1.
power_rec(x, n) using exponentiation by squaring.
gcd_rec(a, b) using Euclid’s algorithm.
flatten_rec(nested) flatten an arbitrarily nested list of lists.
count_digits_rec(n) count digits (handle 0 and negatives).
replace_rec(s, old, new) replace all occurrences without using str.replace.
sum_nested_dict(d) recursively sum all numeric values in nested dicts/lists.
merge_sort_rec(nums) implement merge sort; return sorted list.

E) Classic Recursive / Backtracking / Divide-and-Conquer 
Generate all subsets (power set) of a list; return list of lists.
Generate all permutations of a list (no itertools).
Generate all well-formed parentheses strings for n pairs.
Solve the subset sum decision problem: is there a subset that sums to target? Return True/False.
Return all combinations of k numbers chosen from 1..n.
Word break: given a string and a dictionary, can it be segmented into valid words? Return one valid segmentation or None.
N-Queens: return one valid board for n, or all boards for small n.
Rat/Maze path: given a grid with obstacles (0/1), find a path from (0,0) to (m-1,n-1) moving 4-dirs.
Phone keypad combinations from digits (e.g., “23” → ["ad","ae","af",...]).
Generate all binary strings of length n with no consecutive 1s.

F) Mixed/Challenge Function & Lambda Recursion 
Implement a memoized Fibonacci fib_memo(n) using a function closure (no global dict).
Build fixed_point(f, x0, tol=1e-6, max_iter=1000) using recursion until |f(x)-x|<tol.
Write deep_apply(obj, fn) that applies fn to every leaf value inside nested lists/tuples/dicts; preserve structure.
Given nested JSON (dict/list), write pluck(obj, path) where path like "a.b[2].c" extracts value via recursion.
Write compose_many(*funcs) supporting both compose_many(f,g)(x) and compose_many()(x) (identity). Use lambdas internally.
