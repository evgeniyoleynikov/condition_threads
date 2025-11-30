import threading
import time
import random

#список глобальных переменных
current_command=None;
condition = threading.Condition()
active_workers_count=2; #у нас для начала будут 2 активных потока


def command_processor():
    global current_command, active_workers_count
    while True:
        if active_workers_count <=0:
            print("Активных потоков нет, диспетчер комманд прекращает работы....")
            break
        with condition:
           comm_number = random.randint(1, 3)
           if comm_number == 1:
              current_command = "load"
           if comm_number == 2:
              current_command = "process"
           if comm_number == 3:
              current_command = "shutdown"
           print(current_command)
           condition.notify()
        time.sleep(5)


def worker(th_number):
    global current_command, active_workers_count
    print(f"[Поток {th_number}]: Запущен. Ожидаю команды...")
    while True:
        condition.acquire()
        try:
            condition.wait()
            command = current_command
            print(f"[Поток{th_number}]: --> Получена команда: '{command}'")
            if command == "shutdown":
                active_workers_count=active_workers_count-1
                print(f"Поток {th_number} завершает работу до лучших времен")
                break

        finally:
            condition.release()

print("--- Запуск основной программы ---")
if __name__ == '__main__':
    #Создаем потоки
    t_dispatcher = threading.Thread(target=command_processor)
    t_worker1 = threading.Thread(target=worker, args=(1,))
    t_worker2 = threading.Thread(target=worker, args=(2,))

    # 2. Запускаем потоки
    t_worker1.start()
    t_worker2.start()
    # Диспетчер запускается последним, чтобы рабочие потоки уже ждали
    t_dispatcher.start()

    # 3. Ожидаем завершения потока диспетчера
    t_dispatcher.join()

