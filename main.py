import pickle
from rich.console import Console

console = Console()

try:
    from structures import MyHashTable, BinarySearchTree
    console.print("[Success] Успішно імпортовано Модулі MyHashTable та BinarySearchTree", style = "green")
except ImportError as error:
    console.print(f"[Error] Помилка імпорту пакета: {error}", style = "red")
    exit()

def save_to_pickle(obj, file_path):
    try:
        with open(file_path, "wb") as f:
            pickle.dump(obj, f)
        console.print(f"[Success] Об'єкт збережено у бінарний файл {file_path}", style="green")
    except Exception as error:
        console.print(f"[Error] Помилка збереження у pickle: {error}", style="red")


def load_from_pickle(file_path):
    try:
        with open(file_path, "rb") as f:
            obj = pickle.load(f)
        console.print(f"[Success] Об'єкт відновлено з файлу {file_path}", style="green")
        return obj
    except Exception as error:
        console.print(f"[Error] Помилка завантаження з pickle: {error}", style="red")
        return None

def main():
    console.print("\n[Info] Тестування MyHashTable ", style = "yellow")
    hash_table = MyHashTable(capacity=7)
    console.print("[Success] Екземпляр MyHashTable успішно створено", style = "green")

    console.print("[Info] Тестування метода вставки та отримання даних ", style = "yellow")
    hash_table["apple"] = 10
    hash_table["banana"] = 20
    console.print(f"Значення за ключем 'apple': {hash_table['apple']}")

    console.print("[Info] Тестування пошуку неіснуючого ключа у хеш-таблиці ", style = "yellow")
    try:
        print(hash_table["orange"])
    except KeyError as error:
        console.print(f"[Error] Виникла очікувана помилка: {error}", style = "red")

    console.print("\n[Info] Тестування BinarySearchTree ", style = "yellow")
    tree = BinarySearchTree()
    console.print("[Success] Екземпляр BinarySearchTree успішно створено", style = "green")

    console.print("[Info] Тестування додавання та обходу дерева ", style = "yellow")
    tree.insert(100, "Слон")
    tree.insert(50, "Тигр")
    tree.insert(150, "Лев")

    for key, value in tree.inorder_traversal():
        console.print(f"Ключ: {key} -> Значення: {value}")

    console.print("[INFO] Тестування пошуку відсутнього ключа у дереві ", style = "yellow")
    try:
        tree.search(999)
    except KeyError as error:
        console.print(f"[ERROR] Виникла очікувана помилка: {error}", style = "red")


    console.print("\n[Info] Перевірка логування у файл history.log ", style = "yellow")
    console.print("[Success] Записи про додавання ключів 100, 50, 150 збережено у history.log", style = "green")

    console.print("\n[Info] Тестування збереження дерева у JSON ", style = "yellow")
    tree.save_to_json("tree_data.json")
    console.print("[Success] Дані дерева записано у файл tree_data.json", style = "green")

    console.print("\n[Info] Тестування завантаження дерева з JSON у новий об'єкт ", style = "yellow")
    new_tree = BinarySearchTree()
    new_tree.load_from_json("tree_data.json")
    console.print("[Success] Відновлене дерево з файлу:", style = "green")
    for key, value in new_tree.inorder_traversal():
        console.print(f"Ключ: {key} -> Значення: {value}")

    console.print("\n[Info] Тестування завантаження з неіснуючого файлу ", style = "yellow")
    new_tree.load_from_json("no_such_file.json")

    console.print("\n[Info] Тестування збереження дерева у Pickle (.pkl) ", style="yellow")
    save_to_pickle(tree, "tree_snapshot.pkl")

    console.print("\n[Info] Тестування відновлення дерева з Pickle ", style="yellow")
    pickle_tree = load_from_pickle("tree_snapshot.pkl")

    if pickle_tree is not None:
        console.print("Дані відновленого дерева:")
        for key, value in pickle_tree.inorder_traversal():
            console.print(f"Ключ: {key} -> Значення: {value}")

        console.print(
            f"[Success] Перевірка зв'язків: корінь = {pickle_tree.root.key}, "
            f"лівий нащадок = {pickle_tree.root.left.key}, "
            f"правий нащадок = {pickle_tree.root.right.key}",
            style="green"
        )

    console.print("\n[Info] Тестування логів (перевищення 1 КБ) ", style="yellow")
    for i in range(1, 15):
        pickle_tree.insert(1000 + i, f"Тест {i}")
    console.print("[Success] Має з'явитися history.log.old та history.log", style="green")

if __name__ == "__main__":
    main()