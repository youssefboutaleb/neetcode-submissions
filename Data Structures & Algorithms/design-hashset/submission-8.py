
class AVL:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 0


# General helpers

def get_height(node: AVL | None):
    if node is None:
        return -1
    return node.height


def get_balance(node: AVL | None):
    if node is None:
        return 0
    return get_height(node.left) - get_height(node.right)


def update_height(node: AVL):
    node.height = 1 + max(
        get_height(node.left),
        get_height(node.right)
    )


# Rotations

def rightRotate(p):
    d = p.left
    e = d.right

    d.right = p
    p.left = e

    update_height(p)
    update_height(d)

    return d


def leftRotate(p):
    d = p.right
    e = d.left

    d.left = p
    p.right = e

    update_height(p)
    update_height(d)

    return d


# Insertion

def insert(node, data):
    if node is None:
        return AVL(data)

    if data < node.value:
        node.left = insert(node.left, data)
    elif data > node.value:
        node.right = insert(node.right, data)
    else:
        return node  # Ignore duplicates

    update_height(node)
    balance = get_balance(node)

    # Left Left
    if balance > 1 and get_balance(node.left) >= 0:
        return rightRotate(node)

    # Left Right
    if balance > 1 and get_balance(node.left) < 0:
        node.left = leftRotate(node.left)
        return rightRotate(node)

    # Right Right
    if balance < -1 and get_balance(node.right) <= 0:
        return leftRotate(node)

    # Right Left
    if balance < -1 and get_balance(node.right) > 0:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    return node


# Deletion helpers

def minValueNode(node):
    while node.left is not None:
        node = node.left
    return node


# Deletion

def delete(node, data):
    if node is None:
        return None

    if data < node.value:
        node.left = delete(node.left, data)
    elif data > node.value:
        node.right = delete(node.right, data)
    else:
        # Case 1: No left child
        if node.left is None:
            return node.right

        # Case 2: No right child
        elif node.right is None:
            return node.left

        # Case 3: Two children
        temp = minValueNode(node.right)
        node.value = temp.value
        node.right = delete(node.right, temp.value)

    # Update height
    update_height(node)
    balance = get_balance(node)

    # Left Left
    if balance > 1 and get_balance(node.left) >= 0:
        return rightRotate(node)

    # Left Right
    if balance > 1 and get_balance(node.left) < 0:
        node.left = leftRotate(node.left)
        return rightRotate(node)

    # Right Right
    if balance < -1 and get_balance(node.right) <= 0:
        return leftRotate(node)

    # Right Left
    if balance < -1 and get_balance(node.right) > 0:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    return node
def get(node,data):
    if node is None:
        return False
    if data < node.value:
        return get(node.left,data)
    elif data > node.value:
        return get(node.right,data)
    else:
        return True


class MyHashSet:

    def __init__(self):
        self.avl= None
    def add(self, key: int) -> None:
        self.avl = insert(self.avl, key)
    def remove(self, key: int) -> None:
        self.avl = delete(self.avl, key)
    def contains(self, key: int) -> bool:
        return get(self.avl,key)

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)