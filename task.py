class Stack:
    def __init__(self):
        self._data = []

    def push(self, value):
        try:
            if isinstance(value, str):
                if '.' in value:
                    val = float(value)
                else:
                    val = int(value)
            else:
                val = value
            val = float(val) if isinstance(val, float) or isinstance(val, int) else float(val)
        except Exception:
            raise ValueError("Push: значення має бути числом (int/float).")
        if abs(val - int(val)) < 1e-12:
            val = int(val)
        self._data.append(val)

    def pop(self):
        if not self._data:
            raise IndexError("Pop: стек порожній.")
        return self._data.pop()

    def size(self):
        return len(self._data)

    def maxitem(self):
        if not self._data:
            raise ValueError("Maxitem: стек порожній.")
        return max(self._data)

    def minitem(self):
        if not self._data:
            raise ValueError("Minitem: стек порожній.")
        return min(self._data)

    def clear(self):
        self._data.clear()
        return "Стек очищено."

    def __str__(self):
        return f"Стек (зверху справа): {self._data}"

def interactive_loop():
    st = Stack()
    print("=== Програма: Стек (інтерактивний режим) ===")
    print("Введіть 'help' для виведення списку команд.")
    while True:
        try:
            cmd = input(">>> ").strip()
        except EOFError:
            raise
        if not cmd:
            continue
        parts = cmd.split()
        action = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else None

        try:
            if action in ("push", "p"):
                if arg is None:
                    print("Вкажіть число: push <число>")
                    continue
                st.push(arg)
                print(f"Додано: {st._data[-1]}")
            elif action in ("pop", "r"):
                val = st.pop()
                print(f"Видалено: {val}")
            elif action in ("size", "s"):
                print("Кількість елементів:", st.size())
            elif action in ("max", "M"):
                print("Максимальний елемент:", st.maxitem())
            elif action in ("min", "m"):
                print("Мінімальний елемент:", st.minitem())
            elif action in ("clear", "c"):
                print(st.clear())
            elif action in ("show", "q"):
                print(st)
            elif action in ("help", "h"):
                print("Команди: push <число>, pop, size, max, min, clear, show, help, exit")
            elif action in ("exit", "e"):
                print("Вихід.")
                break
            else:
                print("Невідома команда.")
        except Exception as ex:
            print("Помилка:", ex)

def demo_run():
    st = Stack()
    demo_values = [3, 7.5, -2, 100, 0, 42]
    print("=== Демонстрація роботи стеку ===")
    print("Додано значення:", demo_values)
    for v in demo_values:
        st.push(v)
        print(" push", v, " -> size:", st.size())

    print("\nПоточний стек:", st)
    print("maxitem ->", st.maxitem())
    print("minitem ->", st.minitem())
    print("pop ->", st.pop())
    print("Після pop:", st)
    print("size ->", st.size())
    print("clear ->", st.clear())
    print("Після clear:", st)
    try:
        print("Спроба maxitem на порожньому стеку:")
        print(st.maxitem())
    except Exception as e:
        print("Помилка:", e)

try:
    interactive_loop()
except Exception:
    print("\n(Інтерактивний ввід недоступний; виконується демонстраційний приклад.)\n")
    demo_run()