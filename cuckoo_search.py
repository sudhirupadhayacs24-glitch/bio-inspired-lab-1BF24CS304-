
import random
import math

def cuckoo_search(n=25, pa=0.25, iterations=100,
                  low=-10, high=10, seed=5):

    random.seed(seed)

    # Objective function
    def fitness(x):
        return x**2

    # Initialize nests
    nests = [random.uniform(low, high) for _ in range(n)]

    best = min(nests, key=fitness)

    for it in range(1, iterations + 1):

        # Generate new solutions using Levy flight
        for i in range(n):
            step = random.gauss(0, 1)
            new_nest = nests[i] + 0.1 * step

            new_nest = max(low, min(high, new_nest))

            j = random.randrange(n)

            if fitness(new_nest) < fitness(nests[j]):
                nests[j] = new_nest

        # Abandon a fraction of worst nests
        nests.sort(key=fitness)

        abandon = int(pa * n)

        for i in range(n - abandon, n):
            nests[i] = random.uniform(low, high)

        # Update best solution
        current_best = min(nests, key=fitness)

        if fitness(current_best) < fitness(best):
            best = current_best

        if it % 10 == 0:
            print(
                f"Iteration {it}: "
                f"Best solution = {best:.6f}, "
                f"Fitness = {fitness(best):.6f}"
            )

    print("\nFinal Best Solution:", best)
    print("Minimum Fitness:", fitness(best))

    return best


if __name__ == "__main__":
    cuckoo_search()
