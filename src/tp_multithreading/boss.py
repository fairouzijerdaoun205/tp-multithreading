from multiprocessing.managers import BaseManager

from tp_multithreading.task  import Task


class QueueManager(BaseManager):
    pass


QueueManager.register("get_task_queue")
QueueManager.register("get_result_queue")


def main():
    manager = QueueManager(
        address=("127.0.0.1", 50000),
        authkey=b"tp2"
    )
    manager.connect()

    task_queue = manager.get_task_queue()
    result_queue = manager.get_result_queue()

    # Create 10 tasks
    tasks = [Task(identifier=i) for i in range(10)]

    print("Boss: Sending 10 tasks...")

    for task in tasks:
        task_queue.put(task)

    # Stop the two minions after all tasks
    task_queue.put(None)
    task_queue.put(None)

    print("Boss: Waiting for results...")

    results = []

    for _ in range(10):
        result = result_queue.get()
        results.append(result)

        valid = all(
            abs(value) < 1e-6
            for value in (result.a @ result.x - result.b)
        )

        print(
            f"Task {result.identifier}: "
            f"time={result.time:.3f}s, "
            f"valid={valid}"
        )

    print(f"Boss: Received {len(results)} results.")
    print("Boss: All tasks completed.")


if __name__ == "__main__":
    main()
