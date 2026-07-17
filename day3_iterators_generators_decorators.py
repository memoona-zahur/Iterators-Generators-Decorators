"""
Python, Deeper III - Iterators, Generators & Decorators

Six katas:
1. Lazy counting generator
2. List loop ---> generator
3. @timer decorator (with functools.wraps)
4. Apply @timer to a Tuesday kata function
5. Kill the index loop (enumerate / zip)
6. Correct caching (naive Fibonacci vs functools.lru_cache)
"""

import time
import functools
from itertools import islice, chain


# Kata 1 - Lazy counting generator

# A generator function - it never builds a list. Each call to next() runs
# the body until the next `yield`, pauses there keeping local state, and
# resumes exactly there on the following call.

def count_up_to(n):
    """Yield 1, 2, ..., n one at a time. No list is ever built."""
    current = 1
    while current <= n:
        yield current
        current += 1



# Kata 2 - List loop ---> generator

# Tomorrow's kata built a full list: [name.upper() for name in names if len(name) > 3]
# That comprehension already builds the whole list in memory immediately.
# Here it's rewritten as a generator - values are produced one at a time,
# on demand, instead of all at once.

def filter_long_names_list(names):
    """Original: builds and returns a full list immediately (Tomorrow's version)."""
    return [name.upper() for name in names if len(name) > 3]


def filter_long_names_gen_version(names):
    """
    Generator version: a generator expression. No list is built --- each
    name is only uppercased and yielded when the caller asks for the next
    value (e.g. inside a for loop, or via next()).
    """
    return (name.upper() for name in names if len(name) > 3)


# What's different at runtime:
# - filter_long_names_list(names) does all the work immediately and
#   returns a list sitting fully in memory.
# - filter_long_names_gen_version(names) does almost nothing when called - it just
#   returns a generator object. The actual filtering/uppercasing happens
#   lazily, one name at a time, only as the generator is iterated. For a
#   huge `names` list, the generator version never holds more than one
#   name's result in memory at once.



# Kata 3 - @timer decorator

# A decorator is a function that takes a function and returns a (usually
# wrapping) function. functools.wraps copies the original function's
# __name__/docstring/etc onto the wrapper, so introspection still shows the
# real function's identity instead of "wrapper".

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timer] {func.__name__} took {elapsed:.6f}s")
        return result
    return wrapper



# Kata 4 - Apply @timer to a Tomorrow kata function

# withdraw() is from Tomorrow's custom-exception kata. Decorating it with
# @timer should print the elapsed time AND still report its real name
# ("withdraw"), not "wrapper" - that's the functools.wraps payoff.

class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        message = f"Cannot withdraw {amount}: balance is only {balance}"
        super().__init__(message)
        self.balance = balance
        self.amount = amount


@timer
def withdraw(balance, amount):
    """Withdraw amount from balance, raising InsufficientFundsError if amount > balance."""
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount



# Kata 5 - Kill the index loop (enumerate / zip)

def print_items_indexed_bad_way(items):
    """range(len(...)) + index lookup."""
    for i in range(len(items)):
        print(i, items[i])


def print_items_indexed_better_way(items):
    """Same result, enumerate gives the index directly."""
    for i, item in enumerate(items):
        print(i, item)


def pair_two_lists_bad_way(names, scores):
    """manual index loop to walk two lists together."""
    pairs = []
    for i in range(len(names)):
        pairs.append((names[i], scores[i]))
    return pairs


def pair_two_lists_better_way(names, scores):
    """Same result, zip two sequences together directly."""
    return list(zip(names, scores))


def combine_two_lists_chain(list1, list2):
    """
    itertools.chain treats several iterables as one, without building
    a new combined list first (unlike list1 + list2, which copies both
    lists into a new list immediately).
    """
    return list(chain(list1, list2))


# ---------------------------------------------------------------------------
# Kata 6 - Correct caching: naive Fibonacci vs functools.lru_cache
# ---------------------------------------------------------------------------
# def f(x, cache={}) bug was ACCIDENTAL caching: one shared dict,
# created once, with no eviction policy and no control over it - a bug you
# tripped into by accident.
#
# @functools.lru_cache is INTENTIONAL caching done correctly: it memoizes
# return values per distinct set of arguments, with a real eviction policy
# (least-recently-used), and you opted into it on purpose.

def fib_naive(n):
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


@functools.lru_cache(maxsize=None)
def fib_cached(n):
    if n < 2:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)


if __name__ == "__main__":

    print("==== Kata 1: Lazy counting generator ====")
    print(list(count_up_to(5)))  # materialize just to display the result



    print("\n==== Kata 2: List loop ---> generator ====")
    names = ["ali", "bisma", "chanda", "eve"]
    print("List version:", filter_long_names_list(names))

    gen_version = filter_long_names_gen_version(names)
    print("Generator object:", gen_version)  # shows it's a generator, nothing computed yet
    # print("Generator values:", list(gen_version))  # now it's actually consumed
    
    # Demonstrate that the generator yields values one at a time
    print(next(gen_version))
    print(next(gen_version))
    # print(next(gen_version))
    # print(next(gen_version))



    print("\n==== Kata 3 & 4: @timer decorator applied to withdraw() ====")
    print("Function name after decorating:", withdraw.__name__)  # should be "withdraw", not "wrapper"
    print("Docstring preserved:", withdraw.__doc__)
    result = withdraw(100, 30)
    print("Result:", result)
    try:
        withdraw(100, 150)
    except InsufficientFundsError as e:
        print(f"Caught: {e}")



    print("\n==== Kata 5: enumerate / zip ====")
    fruits = ["apple", "banana", "mango"]
    print_items_indexed_better_way(fruits)

    names2 = ["Alia", "Bisma", "Hina"]
    scores = [90, 85, 95]
    print("zip pairs:", pair_two_lists_better_way(names2, scores))


    print("\n==== itertools.chain ====")
    morning_tasks = ["check-in", "task-receive"]
    afternoon_tasks = ["task-update", "check-out"]
    all_tasks = list(chain(morning_tasks, afternoon_tasks))
    print("Chained tasks:", all_tasks)


    print("\n==== islice on a generator ====")
    # A generator has no __getitem__, so gen[2:5] would raise TypeError.
    # itertools.islice takes a lazy slice instead, without materializing
    # everything before it into a list first.
    g = count_up_to(20)
    first_slice = list(islice(g, 2, 5))
    print("islice(count_up_to(20), 2, 5):", first_slice)



    print("\n==== Kata 6: naive Fibonacci vs @lru_cache ====")
    start = time.perf_counter()
    naive_result = fib_naive(30)
    naive_time = time.perf_counter() - start
    print(f"fib_naive(30) = {naive_result}  (took {naive_time:.4f}s)")

    start = time.perf_counter()
    cached_result = fib_cached(30)
    cached_time = time.perf_counter() - start
    print(f"fib_cached(30) = {cached_result}  (took {cached_time:.6f}s)")

    start = time.perf_counter()
    cached_result_again = fib_cached(30)
    cached_time_again = time.perf_counter() - start
    print(f"fib_cached(30) again = {cached_result_again}  (took {cached_time_again:.8f}s, served from cache)")

    print(
        "\nWhy this caching is safe (unlike the previous bug): lru_cache is opted "
        "into deliberately, keys results by the actual arguments passed, and "
        "has a real eviction policy - it's explicit and controlled, not a "
        "single mutable object silently shared and mutated across every call."
    )
