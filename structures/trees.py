import json
from pathlib import Path
from datetime import datetime

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key, value):
        if self.root is None:
            self.root = Node(key, value)
        else:
            self.__insert(self.root, key, value)
        
        self._log_insert(key)

    def __insert(self, current, key, value):
        if key == current.key:
            current.value = value
        elif key < current.key:
            if current.left is None:
                current.left = Node(key, value)
            else:
                self.__insert(current.left, key, value)
        else:
            if current.right is None:
                current.right = Node(key, value)
            else:
                self.__insert(current.right, key, value)

    def search(self, key):
        return self.__search(self.root, key)

    def __search(self, current, key):
        if current is None:
            raise KeyError(f"Ключ '{key}' не знайдено")

        if key == current.key:
            return current.value
        elif key < current.key:
            return self.__search(current.left, key)
        else:
            return self.__search(current.right, key)

    def find_min(self):
        if self.root is None:
            return None

        current = self.root
        while current.left is not None:
            current = current.left

        return (current.key, current.value)

    def find_max(self):
        if self.root is None:
            return None

        current = self.root
        while current.right is not None:
            current = current.right

        return (current.key, current.value)

    def inorder_traversal(self):
        return self.__InOrder(self.root)

    def __InOrder(self, node):
        if node is None:
            return

        for item in self.__InOrder(node.left):
            yield item

        yield (node.key, node.value)

        for item in self.__InOrder(node.right):
            yield item

    def get_height(self):
        if self.root is None:
            return 0

        height = 0
        nodes = [self.root]

        while nodes:
            height += 1
            level = []

            for node in nodes:
                if node.left is not None:
                    level.append(node.left)
                if node.right is not None:
                    level.append(node.right)

            nodes = level

        return height

    def find_range(self, min_key, max_key):
        result = []

        for key, value in self.inorder_traversal():
            if key >= min_key and key <= max_key:
                result.append((key, value))
            if key > max_key:
                break

        return result

    def delete(self, key):
        self.root = self.__delete(self.root, key)

    def __delete(self, current, key):
        if current is None:
            raise KeyError(f"Ключ '{key}' не знайдено")

        if key < current.key:
            current.left = self.__delete(current.left, key)
        elif key > current.key:
            current.right = self.__delete(current.right, key)
        else:
            if current.left is None and current.right is None:
                return None

            if current.left is None:
                return current.right
            if current.right is None:
                return current.left

            min_node = current.right
            while min_node.left is not None:
                min_node = min_node.left

            current.key = min_node.key
            current.value = min_node.value

            current.right = self.__delete(current.right, min_node.key)

        return current

    def is_valid_bst(self):
        return self.__is_valid_bst(self.root, None, None)

    def __is_valid_bst(self, node, min_key, max_key):
        if node is None:
            return True

        if min_key is not None:
            if node.key <= min_key:
                return False

        if max_key is not None:
            if node.key >= max_key:
                return False

        left_valid = self.__is_valid_bst(node.left, min_key, node.key)
        right_valid = self.__is_valid_bst(node.right, node.key, max_key)

        return left_valid and right_valid

    def save_to_json(self, file_path):
        path = Path(file_path)
        data = []
        for key, value in self.inorder_traversal():
            data.append({"key": key, "value": value})

        try:
            with path.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
        except OSError as error:
            print(f"Помилка запису у файл {path}: {error}")

    def load_from_json(self, file_path):
        path = Path(file_path)

        if path.exists() == False:
            print("Помилка: файл не знайдено!")
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.root = None
            for item in data:
                k = item["key"]
                v = item["value"]
                self.insert(k, v)

            print("Дерево успішно завантажено з файлу!")
        except Exception as e:
            print("Помилка: файл пошкоджений або має неправильний формат:", e)

    def _log_insert(self, key):
        log_path = Path("history.log")
        old_log_path = Path("history.log.old")

        if log_path.exists():
            file_size = log_path.stat().st_size
            if file_size > 1024:
                if old_log_path.exists():
                    old_log_path.unlink()
                log_path.rename(old_log_path)
                with open(log_path, "w", encoding="utf-8") as f:
                    pass

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_line = f"[{timestamp}] Додано елемент: Ключ = {key}\n"
        with log_path.open("a", encoding="utf-8") as file:
            file.write(log_line)

class BSTIterator:
    def __init__(self, root):
        self.stack = []
        current = root
        while current is not None:
            self.stack.append(current)
            current = current.left

    def hasNext(self):
        return len(self.stack) > 0

    def next(self):
        current_node = self.stack.pop()

        if current_node.right is not None:
            temp = current_node.right
            while temp is not None:
                self.stack.append(temp)
                temp = temp.left

        return (current_node.key, current_node.value)