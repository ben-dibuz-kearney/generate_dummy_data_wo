import random
import string
from datetime import datetime, timedelta


def generate_work_orders(wo_count: int, worker_count: int) -> dict:
    """
    Generate a dictionary of work orders.

    Args:
        wo_count:     Number of work orders to generate (each with a unique wo_id).
        worker_count: Number of unique workers to distribute across work orders.

    Returns:
        A dict keyed by wo_id (int) with work order property dicts as values.
    """
    if worker_count > wo_count:
        raise ValueError("worker_count cannot exceed wo_count.")

    # --- Build pools ---
    wo_ids = random.sample(range(10_000_000, 100_000_000), wo_count)
    worker_ids = random.sample(range(10_000_000, 100_000_000), worker_count)

    today = datetime.today().date()
    date_pool = [today - timedelta(days=d) for d in range(7)]

    def random_area() -> str:
        return "".join(random.choices(string.ascii_uppercase, k=2))

    # Guarantee every worker_id appears at least once, then fill remaining slots randomly
    assigned_workers = worker_ids.copy()
    assigned_workers += random.choices(worker_ids, k=wo_count - worker_count)
    random.shuffle(assigned_workers)

    work_orders = {}
    for wo_id, worker_id in zip(wo_ids, assigned_workers):
        work_orders[wo_id] = {
            "wo_id": wo_id,
            "worker_id": worker_id,
            "work_area_id": random_area(),
            "date": random.choice(date_pool),
        }

    return work_orders


if __name__ == "__main__":
    import sys
    import pprint

    args = sys.argv[1:]
    if len(args) != 2:
        print("Usage: python generate_work_orders.py <wo_count> <worker_count>")
        sys.exit(1)

    wo_count, worker_count = int(args[0]), int(args[1])
    result = generate_work_orders(wo_count, worker_count)
    pprint.pprint(result)
    print(f"\n--- {len(result)} work orders | {worker_count} unique workers ---")