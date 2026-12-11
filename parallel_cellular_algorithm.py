
import random
from concurrent.futures import ThreadPoolExecutor



def traffic_cellular(
    grid_size=5,
    max_iter=100,
    min_green=10,
    max_green=90,
    default_green=30,
    seed=None
):
    if seed is not None:
        random.seed(seed)

    green_grid = [
        [default_green] * grid_size
        for _ in range(grid_size)
    ]

    priority_grid = [
        [0] * grid_size
        for _ in range(grid_size)
    ]

    coords = [
        (r, c)
        for r in range(grid_size)
        for c in range(grid_size)
    ]

    overall_best = {"priority": -1}

    for iteration in range(1, max_iter + 1):

        # Generate random traffic sensor readings
        sensor = {
            rc: (
                random.randint(0, 60),
                random.randint(0, 150)
            )
            for rc in coords
        }

        # Calculate priority for each cell
        def compute_priority(rc):
            vehicles, wait = sensor[rc]
            priority = 0

            if wait > 120:
                priority += 15
            elif wait > 60:
                priority += 5

            if vehicles > 40:
                priority += 15
            elif vehicles > 20:
                priority += 5

            return priority

        # Calculate priorities in parallel
        with ThreadPoolExecutor() as pool:
            priorities = dict(
                zip(coords, pool.map(compute_priority, coords))
            )

        # Find the highest-priority cell
        best_rc = max(coords, key=lambda rc: priorities[rc])
        best_priority = priorities[best_rc]

        if best_priority > overall_best["priority"]:
            vehicles, wait = sensor[best_rc]

            overall_best = {
                "priority": best_priority,
                "cell": best_rc,
                "vehicles": vehicles,
                "wait": wait,
                "iteration": iteration
            }

        best_green = green_grid[best_rc[0]][best_rc[1]]

        # Update green-light durations
        new_green = [
            [0] * grid_size
            for _ in range(grid_size)
        ]

        for r, c in coords:
            vehicles, _ = sensor[(r, c)]

            if vehicles > 40:
                new_duration = 60
            elif vehicles > 20:
                new_duration = 40
            elif priorities[(r, c)] > best_priority:
                new_duration = best_green
            else:
                new_duration = 20

            new_green[r][c] = max(
                min_green,
                min(max_green, new_duration)
            )

            priority_grid[r][c] = priorities[(r, c)]

        green_grid = new_green

    # Display final green-light duration grid
    print("\nFinal green duration grid (seconds)")
    for row in green_grid:
        print("  ".join(f"{v:>3}" for v in row))

    # Display final priority grid
    print("\nFinal priority grid")
    for row in priority_grid:
        print("  ".join(f"{v:>3}" for v in row))

    # Display best cell information
    b = overall_best

    green_at_best = (
        60 if b["vehicles"] > 40
        else 40 if b["vehicles"] > 20
        else 20
    )

    print(
        f"\nHighest priority found: {b['priority']} "
        f"at cell ({b['cell'][0]}, {b['cell'][1]}) "
        f"in iteration {b['iteration']}."
    )

    print(
        f"Best cell: vehicles {b['vehicles']}, "
        f"waiting {b['wait']}, green = {green_at_best}s"
    )

    return green_grid, priority_grid


if __name__ == "__main__":
    traffic_cellular()
