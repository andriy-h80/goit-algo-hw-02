
# Необхідно розробити функцію, яка приймає рядок як вхідний параметр,
# додає всі його символи до двосторонньої черги (deque з модуля collections в Python),
# а потім порівнює символи з обох кінців черги, щоб визначити, чи є рядок паліндромом.
# Програма повинна правильно враховувати як рядки з парною, так і з непарною кількістю символів,
# а також бути нечутливою до регістру та пробілів.


from collections import deque


def is_palindrome(s: str) -> bool:
    # 1. Попередня обробка рядка (прибрати пробіли, привести до нижнього регістру)
    word_or_expression = "".join(ch.lower() for ch in s if ch.isalnum())  

    # 2. Створення двосторонньої черги
    d = deque(word_or_expression)

    # 3. Порівнюємо символи з обох кінців
    while len(d) > 1:
        left = d.popleft()
        right = d.pop()

        if left != right:
            return f'Це не паліндром!'

    return f"Вітаю! У нас паліндром!"  

    
def main():
    while True:
        user_input = input('Введіть слово або вираз (або exit для виходу):')
        if user_input.lower() == "exit":
            print('До зустрічі!')
            break
        elif user_input == '':
            print('Введіть щось!')
            continue

        print(is_palindrome(user_input))

        
if __name__ == "__main__":
    main()