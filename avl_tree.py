from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, List


# =========================
# BST (Binary Search Tree)
# =========================

@dataclass
class Node:
    value: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


class BST:
    def __init__(self):
        self.root: Optional[Node] = None

    def insert(self, value: int) -> None:
        """Вставка в BST."""
        if self.root is None:
            self.root = Node(value)
            return

        cur = self.root
        while True:
            if value < cur.value:
                if cur.left is None:
                    cur.left = Node(value)
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(value)
                    return
                cur = cur.right


def find_max(root: Optional[Node]) -> int:
    """Завдання 1: найбільше значення у BST/AVL.
    У BST/AVL максимум — у найправішому вузлі.
    """
    if root is None:
        raise ValueError("Tree is empty")

    cur = root
    while cur.right is not None:
        cur = cur.right
    return cur.value


def find_min(root: Optional[Node]) -> int:
    """Завдання 2: найменше значення у BST/AVL.
    Мінімум — у найлівішому вузлі.
    """
    if root is None:
        raise ValueError("Tree is empty")

    cur = root
    while cur.left is not None:
        cur = cur.left
    return cur.value


def sum_values(root: Optional[Node]) -> int:
    """Завдання 3: сума всіх значень у BST/AVL (DFS-рекурсія)."""
    if root is None:
        return 0
    return root.value + sum_values(root.left) + sum_values(root.right)


# =========================
# Comment Thread
# =========================

class Comment:
    def __init__(self, text: str, author: str):
        self.text = text
        self.author = author
        self.replies: List["Comment"] = []
        self.is_deleted = False

    def add_reply(self, reply: "Comment") -> None:
        self.replies.append(reply)

    def remove_reply(self) -> None:
        """За вимогою: 'видалити відповідь' — тобто позначити цей коментар як видалений."""
        self.text = "Цей коментар було видалено."
        self.is_deleted = True

    def display(self, indent: int = 0) -> None:
        prefix = " " * (4 * indent)

        if self.is_deleted:
            print(f"{prefix}{self.text}")
        else:
            print(f"{prefix}{self.author}: {self.text}")

        for reply in self.replies:
            reply.display(indent + 1)


# =========================
# DEMO
# =========================
if __name__ == "__main__":
    # ---- demo for BST tasks
    tree = BST()
    for x in [10, 5, 15, 2, 7, 12, 20]:
        tree.insert(x)

    print("MAX:", find_max(tree.root))  # 20
    print("MIN:", find_min(tree.root))  # 2
    print("SUM:", sum_values(tree.root))  # 71

    print("\n--- Comments demo ---")
    root_comment = Comment("Яка чудова книга!", "Бодя")
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")

    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)

    reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
    reply1.add_reply(reply1_1)

    reply1.remove_reply()
    root_comment.display()
