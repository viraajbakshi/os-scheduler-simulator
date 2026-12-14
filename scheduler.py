"""
First-Come-First-Served (FCFS) CPU scheduler simulator.

Each process has: a name, an arrival time, and a burst time (how long it needs the CPU).
FCFS runs processes in the order they arrive, one at a time, without interrupting.

Run:  python3 scheduler.py
"""

# (name, arrival_time, burst_time)
PROCESSES = [
    ("P1", 0, 5),
    ("P2", 1, 3),
    ("P3", 2, 8),
    ("P4", 3, 6),
]


def fcfs(processes):
    # Sort by arrival time (ties keep the original order)
    ordered = sorted(processes, key=lambda p: p[1])

    time = 0
    results = []
    for name, arrival, burst in ordered:
        # If the CPU is idle until this process arrives, jump forward
        if time < arrival:
            time = arrival
        start = time
        finish = start + burst
        turnaround = finish - arrival      # total time from arrival to finish
        waiting = turnaround - burst       # time spent waiting in the queue
        results.append((name, arrival, burst, start, finish, waiting, turnaround))
        time = finish
    return results


def print_table(results):
    header = f"{'Process':<8}{'Arrival':<9}{'Burst':<7}{'Start':<7}{'Finish':<8}{'Waiting':<9}{'Turnaround':<10}"
    print(header)
    print("-" * len(header))
    for name, arrival, burst, start, finish, waiting, turnaround in results:
        print(f"{name:<8}{arrival:<9}{burst:<7}{start:<7}{finish:<8}{waiting:<9}{turnaround:<10}")

    n = len(results)
    avg_wait = sum(r[5] for r in results) / n
    avg_turn = sum(r[6] for r in results) / n
    print()
    print(f"Average waiting time:    {avg_wait:.2f}")
    print(f"Average turnaround time: {avg_turn:.2f}")


if __name__ == "__main__":
    print_table(fcfs(PROCESSES))
