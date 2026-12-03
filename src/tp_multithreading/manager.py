from multiprocessing import Queue
from multiprocessing.managers import BaseManager

task_queue = Queue()
result_queue = Queue()


class QueueManager(BaseManager):
    pass


QueueManager.register("get_task_queue", callable=lambda: task_queue)
QueueManager.register("get_result_queue", callable=lambda: result_queue)


if __name__ == "__main__":
    manager = QueueManager(
        address=("127.0.0.1", 50000),
        authkey=b"tp2"
    )

    server = manager.get_server()

    print("Manager started on port 50000")
    server.serve_forever()
