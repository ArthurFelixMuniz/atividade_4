import random

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.value = key
        self.height = 1  # Inicialmente, a altura de um nó é 1

class AVLTree:
    def __init__(self):
        self.root = None

    # Método para obter a altura de um nó
    def height(self, node):
        if node is None:
            return 0
        return node.height

    # Método para calcular o fator de balanceamento
    def balance_factor(self, node):
        if node is None:
            return 0
        return self.height(node.left) - self.height(node.right)

    # Rotações
    # Rotação simples à direita
    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        # Realiza a rotação
        x.right = y
        y.left = T2

        # Atualiza as alturas
        y.height = max(self.height(y.left), self.height(y.right)) + 1
        x.height = max(self.height(x.left), self.height(x.right)) + 1

        # Retorna o novo nó raiz
        return x

    # Rotação simples à esquerda
    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        # Realiza a rotação
        y.left = x
        x.right = T2

        # Atualiza as alturas
        x.height = max(self.height(x.left), self.height(x.right)) + 1
        y.height = max(self.height(y.left), self.height(y.right)) + 1

        # Retorna o novo nó raiz
        return y

    # Rotação dupla à esquerda
    def left_right_rotate(self, node):
        node.left = self.left_rotate(node.left)
        return self.right_rotate(node)

    # Rotação dupla à direita
    def right_left_rotate(self, node):
        node.right = self.right_rotate(node.right)
        return self.left_rotate(node)

    # Inserção
    def insert(self, node, key):
        if node is None:
            return Node(key)

        if key < node.value:
            node.left = self.insert(node.left, key)
        else:
            node.right = self.insert(node.right, key)

        # Atualiza a altura do nó
        node.height = 1 + max(self.height(node.left), self.height(node.right))

        # Calcula o fator de balanceamento
        balance = self.balance_factor(node)

        # Verifica se o nó está desbalanceado e aplica a rotação adequada
        if balance > 1 and key < node.left.value:
            return self.right_rotate(node)
        if balance < -1 and key > node.right.value:
            return self.left_rotate(node)
        if balance > 1 and key > node.left.value:
            return self.left_right_rotate(node)
        if balance < -1 and key < node.right.value:
            return self.right_left_rotate(node)

        return node

    # Função para inserir a chave na árvore
    def insert_key(self, key):
        self.root = self.insert(self.root, key)

    # Função para imprimir a árvore de forma simples
    def print_tree(self, node, level=0, prefix="Root: "):
        if node is not None:
            print(" " * (level * 4) + prefix + str(node.value))
            self.print_tree(node.left, level + 1, "L--- ")
            self.print_tree(node.right, level + 1, "R--- ")

    # Função para gerar 20 números aleatórios e inserir na árvore
    def generate_random_inserts(self, count=20):
        for _ in range(count):
            self.insert_key(random.randint(1, 100))

# Função principal para testar a árvore
if __name__ == "__main__":
    # Exemplo de sequência de inserção que deve forçar rotações simples
    avl = AVLTree()
    
    # Sequência [10, 20, 30] para rotação simples à esquerda
    print("Inserindo [10, 20, 30] para forçar rotação à esquerda:")
    for num in [10, 20, 30]:
        avl.insert_key(num)
        avl.print_tree(avl.root)
        print("---")

    # Sequência [10, 30, 20] para rotação dupla à esquerda
    avl = AVLTree()
    print("Inserindo [10, 30, 20] para forçar rotação dupla à esquerda:")
    for num in [10, 30, 20]:
        avl.insert_key(num)
        avl.print_tree(avl.root)
        print("---")
    
    # Gerando e inserindo números aleatórios
    avl = AVLTree()
    avl.generate_random_inserts()
    print("Árvore final após inserções aleatórias:")
    avl.print_tree(avl.root)
