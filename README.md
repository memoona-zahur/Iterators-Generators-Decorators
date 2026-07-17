# Iterators, Generators & Decorators

## How to run
```bash
python3 day3_iterators_generators_decorators.py
```
Runs all six katas in order and prints results for each.

## What's in the file

**1. Lazy counting** — `count_up_to(n)` is a generator function (`yield`).
It produces values one at a time instead of building a list.

**2. List loop → generator** — Previous list comprehension
(`filter_long_names_list`) rebuilt as a generator expression
(`filter_long_names_gen_version`). The list version computes everything immediately;
the generator version computes nothing until you actually iterate it.

**3. `@timer` decorator** — wraps a function, prints how long it took to
run. Uses `functools.wraps` so the wrapped function keeps its real
`__name__` and docstring instead of showing up as `"wrapper"`.

**4. Applying `@timer`** — decorates `withdraw()` function.
Output confirms `withdraw.__name__` is still `"withdraw"`.

**5. `enumerate` / `zip`** — `print_items_indexed_bad_way`/`pair_two_lists_bad_way`
show the `range(len(...))` + index-lookup; the `better_way` versions
replace them with `enumerate` (single sequence) and `zip` (two sequences
walked together).

**6. Correct caching** — `fib_naive` is a naive recursive Fibonacci;
`fib_cached` is the same function with `@functools.lru_cache`. Timing
`fib(30)` on both shows the cached version is drastically faster.
Unlike previous `cache={}` bug (one shared dict, accidental, no control),
`lru_cache` is intentional, keyed by the actual arguments, and has a real
eviction policy.

## Bonus
`itertools.islice` is used to lazily slice a generator (`count_up_to(20)`),
since generators don't support `gen[2:5]` directly (no `__getitem__`).

`itertools.chain` is used to combine two lists lazily, without building a new merged list upfront.
# Iterators-Generators-Decorators
