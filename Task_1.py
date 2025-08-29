
# Потрібно розробити програму, яка імітує приймання й обробку заявок:
# програма має автоматично генерувати нові заявки (ідентифіковані унікальним номером або іншими даними),
# додавати їх до черги, а потім послідовно видаляти з черги для "обробки", імітуючи таким чином роботу сервісного центру.
# Для завдання використати Queue з модуля queue в Python для системи обробки заявок.


from queue import Queue
import random


class Request:
    def __init__(self, number):
        self.number = number
        self.questions = random.randint(1,5) 


class Service_center:
    def __init__(self):
        self.requests = Queue()

    def generate_request(self, request):
        self.requests.put(request)
    
    def process_request(self):
        while not self.requests.empty():
            current_request = self.requests.get()
            print(f'Розглядаємо заявку {current_request.number} з кількістю питань {current_request.questions}')
        if self.requests.empty():
            print(f'Черга заявок порожня')


# Створюємо сервісний центр
service_center = Service_center()


# Додаємо заявки
for i in range(5):
    service_center.generate_request(Request(f"номер {i+1}"))


# Розглядаємо заявки
service_center.process_request()
