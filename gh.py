import random
import os

# ========== ЦВЕТА ДЛЯ ТЕРМИНАЛА (ТЁМНАЯ ТЕМА) ==========
# Эти коды делают текст цветным в консоли
class Colors:
    PURPLE = '\033[95m'   # Фиолетовый
    CYAN = '\033[96m'     # Голубой
    GREEN = '\033[92m'    # Зелёный
    YELLOW = '\033[93m'   # Жёлтый
    RED = '\033[91m'      # Красный
    BOLD = '\033[1m'      # Жирный
    RESET = '\033[0m'     # Сброс (обычный цвет)

# Короткие переменные для удобства
C = Colors.CYAN
P = Colors.PURPLE
G = Colors.GREEN
Y = Colors.YELLOW
R = Colors.RED
B = Colors.BOLD
END = Colors.RESET


# ========== ОЧИСТКА ЭКРАНА ==========
def clear_screen():
    """Очищает экран консоли"""
    # Для Windows
    if os.name == 'nt':
        os.system('cls')
    # Для Mac/Linux
    else:
        os.system('clear')


# ========== РИСУНОК ВИСЕЛИЦЫ ==========
def draw_hangman(tries_left):
    """
    Рисует виселицу в зависимости от оставшихся попыток
    tries_left - сколько попыток осталось (от 0 до 6)
    """
    stages = [
        # 0 попыток - полная виселица (проигрыш)
        f"""
        {R}╔═══════╗
        ║       {B}║{END}
        ║       {R}😵
        ║      {R}╱{B}│{R}╲
        ║       {B}│{END}
        ║      {R}╱ ╲
        ║
        ═══════════{END}
        """,
        # 1 попытка
        f"""
        {Y}╔═══════╗
        ║       {B}║{END}
        ║       {Y}😨
        ║      {Y}╱{B}│{Y}╲
        ║       {B}│{END}
        ║      {Y}╱
        ║
        ═══════════{END}
        """,
        # 2 попытки
        f"""
        {Y}╔═══════╗
        ║       {B}║{END}
        ║       {Y}😰
        ║      {Y}╱{B}│{Y}╲
        ║       {B}│{END}
        ║
        ║
        ═══════════{END}
        """,
        # 3 попытки
        f"""
        {G}╔═══════╗
        ║       {B}║{END}
        ║       {G}😊
        ║      {G}╱{B}│{Y}╲
        ║       {B}│{END}
        ║
        ║
        ═══════════{END}
        """,
        # 4 попытки
        f"""
        {G}╔═══════╗
        ║       {B}║{END}
        ║       {G}😊
        ║       {B}│{END}
        ║       {B}│{END}
        ║
        ║
        ═══════════{END}
        """,
        # 5 попыток
        f"""
        {G}╔═══════╗
        ║       {B}║{END}
        ║       {G}😊
        ║
        ║
        ║
        ║
        ═══════════{END}
        """,
        # 6 попыток - только виселица (начало игры)
        f"""
        {C}╔═══════╗
        ║       {B}║{END}
        ║
        ║
        ║
        ║
        ║
        ═══════════{END}
        """
    ]
    
    # Возвращаем нужный этап
    return stages[tries_left]


# ========== СПИСОК СЛОВ ==========
# Можешь добавить свои слова!
WORDS = [
    'PYTHON', 'ПРОГРАММИСТ', 'КОДИНГ', 'КОМПЬЮТЕР', 'КЛАВИАТУРА',
    'ИНТЕРНЕТ', 'GITHUB', 'ФУНКЦИЯ', 'ПЕРЕМЕННАЯ', 'АЛГОРИТМ',
    'JAVASCRIPT', 'HTML', 'CSS', 'DISCORD', 'STEAM',
    'MINECRAFT', 'VALORANT', 'ДОТА', 'КОНТЕР', 'ФОРТНАЙТ'
]


# ========== ПОКАЗАТЬ ЗАГОЛОВОК ==========
def show_header():
    """Показывает красивый заголовок игры"""
    print(f"\n{P}{'='*50}")
    print(f"{B}{C}          🎮 ВИСЕЛИЦА - УГАДАЙ СЛОВО 🎮{END}")
    print(f"{P}{'='*50}{END}\n")


# ========== ПОКАЗАТЬ СЛОВО С ПРОБЕЛАМИ ==========
def display_word(word, guessed_letters):
    """
    Показывает слово с угаданными буквами
    Неугаданные буквы заменяются на _
    """
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += f"{G}{letter}{END} "  # Угаданная буква зелёная
        else:
            display += f"{C}_ {END}"  # Неугаданная = _
    return display


# ========== ГЛАВНАЯ ИГРА ==========
def play_game():
    """Основная функция игры"""
    
    # Выбираем случайное слово
    word = random.choice(WORDS).upper()
    
    # Переменные игры
    guessed_letters = []  # Угаданные буквы
    wrong_letters = []    # Неправильные буквы
    tries = 6             # Количество попыток
    
    # Главный игровой цикл
    while True:
        clear_screen()
        show_header()
        
        # Показываем виселицу
        print(draw_hangman(tries))
        
        # Показываем слово
        print(f"\n{B}Слово:{END} {display_word(word, guessed_letters)}\n")
        
        # Показываем попытки
        print(f"{Y}Попыток осталось: {B}{tries}{END}")
        
        # Показываем неправильные буквы
        if wrong_letters:
            print(f"{R}Неправильные буквы: {', '.join(wrong_letters)}{END}")
        
        # Показываем угаданные буквы
        if guessed_letters:
            print(f"{G}Угаданные буквы: {', '.join(sorted(guessed_letters))}{END}")
        
        # ===== ПРОВЕРКА ПОБЕДЫ =====
        # Проверяем все ли буквы угаданы
        if all(letter in guessed_letters for letter in word):
            print(f"\n{G}{'='*50}")
            print(f"{B}🎉 ПОБЕДА! 🎉{END}")
            print(f"Слово было: {G}{B}{word}{END}")
            print(f"{G}{'='*50}{END}\n")
            break
        
        # ===== ПРОВЕРКА ПРОИГРЫША =====
        if tries == 0:
            print(f"\n{R}{'='*50}")
            print(f"{B}💀 ПРОИГРЫШ 💀{END}")
            print(f"Слово было: {R}{B}{word}{END}")
            print(f"{R}{'='*50}{END}\n")
            break
        
        # ===== ВВОД БУКВЫ =====
        print(f"\n{C}{'─'*50}{END}")
        guess = input(f"{B}Введи букву: {END}").upper()
        
        # Проверка ввода
        if len(guess) != 1:
            input(f"{R}Введи только ОДНУ букву! Нажми Enter...{END}")
            continue
        
        if not guess.isalpha():
            input(f"{R}Введи только БУКВУ! Нажми Enter...{END}")
            continue
        
        if guess in guessed_letters or guess in wrong_letters:
            input(f"{Y}Ты уже вводил эту букву! Нажми Enter...{END}")
            continue
        
        # ===== ПРОВЕРКА БУКВЫ =====
        if guess in word:
            # Правильная буква!
            guessed_letters.append(guess)
        else:
            # Неправильная буква
            wrong_letters.append(guess)
            tries -= 1  # Отнимаем попытку


# ========== ГЛАВНОЕ МЕНЮ ==========
def main():
    """Главная функция программы"""
    
    while True:
        clear_screen()
        show_header()
        
        print(f"{C}1.{END} Играть")
        print(f"{C}2.{END} Правила")
        print(f"{C}3.{END} Выход\n")
        
        choice = input(f"{B}Твой выбор: {END}")
        
        if choice == '1':
            play_game()
            input(f"\n{C}Нажми Enter чтобы вернуться в меню...{END}")
        
        elif choice == '2':
            clear_screen()
            show_header()
            print(f"{G}📖 ПРАВИЛА:{END}\n")
            print(f"1. Компьютер загадывает слово")
            print(f"2. Ты угадываешь по одной букве")
            print(f"3. У тебя есть {B}6 попыток{END}")
            print(f"4. Неправильная буква = минус попытка")
            print(f"5. Угадай слово до конца попыток = {G}ПОБЕДА!{END}\n")
            input(f"{C}Нажми Enter чтобы вернуться...{END}")
        
        elif choice == '3':
            clear_screen()
            print(f"\n{P}Спасибо за игру! Пока! 👋{END}\n")
            break
        
        else:
            input(f"{R}Неверный выбор! Нажми Enter...{END}")


# ========== ЗАПУСК ИГРЫ ==========
if __name__ == "__main__":
    main(),