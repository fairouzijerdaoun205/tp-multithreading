from multiprocessing.managers import BaseManager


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

    print("Minion connected. Waiting for tasks...")

    while True:
        task = task_queue.get()

        if task is None:
            print("No more tasks. Minion stopping.")
            break

        print(f"Minion received task {task.identifier}")
        task.work()
        result_queue.put(task)
        print(f"Minion completed task {task.identifier}")


if __name__ == "__main__":
    main()
