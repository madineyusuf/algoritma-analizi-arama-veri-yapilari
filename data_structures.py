class SortedArray:
    """İkili arama ile sıralanmış dizi"""
    def __init__(self):
        self.data = []

    def build(self, keys):
        # Dizi anahtarları sıralayarak bir kez oluşturulur
        self.data = sorted(keys)

    def search(self, key):
        left, right = 0, len(self.data) - 1
        while left <= right:
            mid = (left + right) // 2
            if self.data[mid] == key:
                return True
            elif self.data[mid] < key:
                left = mid + 1
            else:
                right = mid - 1
        return False


class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    """ikili arama ağacı"""
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = BSTNode(key)
            return

        curr = self.root
        while True:
            if key == curr.key:
                return  #Yinelenenler eklemiyoruz
            elif key < curr.key:
                if curr.left is None:
                    curr.left = BSTNode(key)
                    return
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = BSTNode(key)
                    return
                curr = curr.right

    def search(self, key):
        curr = self.root
        while curr is not None:
            if key == curr.key:
                return True
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return False

    def get_height(self):
        """Ağaç yüksekliğinin yinelemeli hesaplanması"""
        if self.root is None:
            return 0
        height = 0
        level = [self.root]
        while level:
            height += 1
            next_level = []
            for node in level:
                if node.left:
                    next_level.append(node.left)
                if node.right:
                    next_level.append(node.right)
            level = next_level
        return height


class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """4 tür dönüşle LL, RR, LR, RL dengeli AVL ağacı"""
    def __init__(self):
        self.root = None

    def _height(self, node):
        return node.height if node else 0

    def _balance_factor(self, node):
        return self._height(node.left) - self._height(node.right) if node else 0

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _rotate_right(self, y):
        # LL dönüş
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x):
        # RR dönüş
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        self._update_height(x)
        self._update_height(y)
        return y

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return AVLNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node  #Yinelenenleri görmezden geliyoruz

        self._update_height(node)
        balance = self._balance_factor(node)

        # 1.Left-Left (LL)
        if balance > 1 and key < node.left.key:
            return self._rotate_right(node)

        # 2.Right-Right (RR)
        if balance < -1 and key > node.right.key:
            return self._rotate_left(node)

        # 3.Left-Right (LR)
        if balance > 1 and key > node.left.key:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # 4.Right-Left (RL)
        if balance < -1 and key < node.right.key:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def search(self, key):
        curr = self.root
        while curr is not None:
            if key == curr.key:
                return True
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return False

    def get_height(self):
        return self._height(self.root)

    def is_balanced(self):
        """Otomatik test için AVL değişmezini kontrol etmek"""
        def check(node):
            if node is None:
                return True, 0
            left_ok, left_h = check(node.left)
            right_ok, right_h = check(node.right)
            balanced = left_ok and right_ok and abs(left_h - right_h) <= 1
            return balanced, 1 + max(left_h, right_h)

        ok, _ = check(self.root)
        return ok


class HashNode:
    def __init__(self, key, next_node=None):
        self.key = key
        self.next = next_node


class HashTable:
    """Zincir yöntemi ve yük faktörü eşiği = 0,75 ile karma tablo"""
    def __init__(self, initial_capacity=16, max_load_factor=0.75):
        self.capacity = initial_capacity
        self.max_load_factor = max_load_factor
        self.size = 0
        self.buckets = [None] * self.capacity

    def _hash(self, key):
        # Tablonun boyutuna getirilen evrensel polinom/yerleşik karma
        return (hash(key) & 0x7FFFFFFF) % self.capacity

    def insert(self, key):
        idx = self._hash(key)
        curr = self.buckets[idx]
        while curr is not None:
            if curr.key == key:
                return  # Ключ уже есть
            curr = curr.next

        # O(1)in arkasındaki zincirin başlangıcına yerleştirme
        self.buckets[idx] = HashNode(key, self.buckets[idx])
        self.size += 1

        if self.size / self.capacity > self.max_load_factor:
            self._rehash()

    def _rehash(self):
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [None] * self.capacity
        self.size = 0

        for head in old_buckets:
            curr = head
            while curr is not None:
                self.insert(curr.key)
                curr = curr.next

    def search(self, key):
        idx = self._hash(key)
        curr = self.buckets[idx]
        while curr is not None:
            if curr.key == key:
                return True
            curr = curr.next
        return False
