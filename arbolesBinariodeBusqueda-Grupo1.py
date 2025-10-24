"""

GUERRERO VILLALOBOS CRISTIAN GAEL – No. control: 257O02706
VIVEROS AGUILAR KEVIN DE JESÚS – NO. Control: 257o02541
"""


import time
import sys
import random
import matplotlib.pyplot as plt
import numpy as np

# --- Configuración Inicial ---
# Establecer un límite de recursión más alto para árboles grandes
sys.setrecursionlimit(2000000)

# =============================================================================
# 1. IMPLEMENTACIÓN DE CLASES
# =============================================================================

# --- Clase Nodo (Común para BST y AVL) ---
class Nodo:
    """Nodo para las estructuras de Árbol Binario."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1  # Altura (necesaria para AVL)

# --- Implementación del Árbol Binario de Búsqueda (BST) ---
class ArbolBST:
    """Implementación de un Árbol Binario de Búsqueda (BST) estándar."""
    def __init__(self):
        self.root = None

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None or node.key == key:
            return node
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Nodo(key)
        if key == node.key:
            return node
        elif key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)
        return node

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return node
        
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            temp = self._minValueNode(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)
        
        return node

    def _minValueNode(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

# --- Implementación del Árbol AVL ---
class ArbolAVL:
    """Implementación de un Árbol AVL auto-balanceado."""
    def __init__(self):
        self.root = None

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None or node.key == key:
            return node
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def _getHeight(self, node):
        if not node:
            return 0
        return node.height

    def _getBalance(self, node):
        if not node:
            return 0
        return self._getHeight(node.left) - self._getHeight(node.right)

    def _updateHeight(self, node):
        if not node:
            return 0
        node.height = 1 + max(self._getHeight(node.left), self._getHeight(node.right))
        return node.height 

    def _rightRotate(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        self._updateHeight(y)
        self._updateHeight(x)
        return x

    def _leftRotate(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self._updateHeight(x)
        self._updateHeight(y)
        return y

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if not node:
            return Nodo(key)
        if key == node.key:
            return node
        elif key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)
            
        self._updateHeight(node)
        balance = self._getBalance(node)
        
        if balance > 1 and key < node.left.key:
            return self._rightRotate(node)
        if balance < -1 and key > node.right.key:
            return self._leftRotate(node)
        if balance > 1 and key > node.left.key:
            node.left = self._leftRotate(node.left)
            return self._rightRotate(node)
        if balance < -1 and key < node.right.key:
            node.right = self._rightRotate(node.right)
            return self._leftRotate(node)
            
        return node

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if not node:
            return node
        
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                temp = node.right
                node = None
                return temp
            elif node.right is None:
                temp = node.left
                node = None
                return temp
            
            temp = self._minValueNode(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        if node is None:
            return node

        self._updateHeight(node)
        balance = self._getBalance(node)
        
        if balance > 1 and self._getBalance(node.left) >= 0:
            return self._rightRotate(node)
        if balance < -1 and self._getBalance(node.right) <= 0:
            return self._leftRotate(node)
        if balance > 1 and self._getBalance(node.left) < 0:
            node.left = self._leftRotate(node.left)
            return self._rightRotate(node)
        if balance < -1 and self._getBalance(node.right) > 0:
            node.right = self._rightRotate(node.right)
            return self._leftRotate(node)
            
        return node

    def _minValueNode(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

# =============================================================================
# 2. HERRAMIENTA DE VISUALIZACIÓN SIMPLE
# =============================================================================

def print_tree(node, level=0, prefix="Raíz: "):
    if node is not None:
        balance_factor = ArbolAVL()._getBalance(node)
        print(" " * (level * 4) + prefix + str(node.key) + f" (H:{node.height}, B:{balance_factor})")
        if node.left is not None or node.right is not None:
            if node.left:
                print_tree(node.left, level + 1, "L--- ")
            else:
                print(" " * ((level + 1) * 4) + "L--- None")
            if node.right:
                print_tree(node.right, level + 1, "R--- ")
            else:
                print(" " * ((level + 1) * 4) + "R--- None")

# =============================================================================
# 3. FUNCIONES DE PRUEBAS DE RENDIMIENTO
# =============================================================================

def generar_datos_promedio(N):
    """Genera una lista de N números únicos en orden aleatorio."""
    datos = list(range(N))
    random.shuffle(datos)
    return datos

def generar_datos_peor_caso_bst(N):
    """Genera una lista ordenada, el peor caso para la inserción en BST."""
    return list(range(N))

def medir_rendimiento(tipo_arbol, datos_insercion, datos_busqueda, datos_eliminacion):
    """
    Mide el tiempo de inserción, búsqueda Y ELIMINACIÓN.
    Devuelve: (tiempo_insercion, tiempo_busqueda, tiempo_eliminacion)
    """
    arbol = tipo_arbol()
    
    # --- Medir Inserción ---
    start_time_insert = time.time()
    for item in datos_insercion:
        arbol.insert(item)
    end_time_insert = time.time()
    tiempo_insercion = end_time_insert - start_time_insert
    
    # --- Medir Búsqueda ---
    start_time_search = time.time()
    for item in datos_busqueda:
        arbol.search(item)
    end_time_search = time.time()
    tiempo_busqueda = end_time_search - start_time_search
    
    # --- Medir Eliminación ---
    start_time_delete = time.time()
    for item in datos_eliminacion:
        arbol.delete(item)
    end_time_delete = time.time()
    tiempo_eliminacion = end_time_delete - start_time_delete
    
    return tiempo_insercion, tiempo_busqueda, tiempo_eliminacion

# =============================================================================
# 4. EJECUCIÓN PRINCIPAL
# =============================================================================

if __name__ == "__main__":

    # --- 4.1. Demostración de Balanceo (Sin cambios) ---
    print("\n" + "="*30)
    print(" DEMOSTRACIÓN DE BALANCEO AVL")
    print("="*30)
    
    avl_demo = ArbolAVL()
    claves_demo = [10, 20, 30] # Causa una rotación RR (Izquierda)
    
    for clave in claves_demo:
        print(f"\n--- Insertando {clave} ---")
        avl_demo.insert(clave)
        print_tree(avl_demo.root)
        
    print("\n" + "="*30)
    print(" PRUEBAS DE RENDIMIENTO")
    print("="*30)
    
    # --- 4.2. Pruebas de Rendimiento (Sin cambios) ---
    
    # N=100k puede tomar varios minutos para el Peor Caso de BST (O(N^2))
    # N_valores = [1000, 10000, 50000] # Prueba rápida
    N_valores = [1000, 10000, 100000] # Prueba moderada

    # Diccionario de resultados expandido
    resultados = {
        "N": [],
        "BST_Peor_Ins": [], "BST_Peor_Bus": [], "BST_Peor_Del": [],
        "BST_Prom_Ins": [], "BST_Prom_Bus": [], "BST_Prom_Del": [],
        "AVL_Prom_Ins": [], "AVL_Prom_Bus": [], "AVL_Prom_Del": [],
        "AVL_Peor_Ins": [], "AVL_Peor_Bus": [], "AVL_Peor_Del": [],
    }

    print(f"Iniciando pruebas para N = {N_valores}...")

    for N in N_valores:
        print(f"\n--- Probando N = {N} ---")
        resultados["N"].append(N)
        
        # --- Generar conjuntos de datos ---
        datos_peor = generar_datos_peor_caso_bst(N)
        datos_prom = generar_datos_promedio(N)
        
        # Datos de eliminación
        datos_prom_shuffled_del = list(datos_prom)
        random.shuffle(datos_prom_shuffled_del)
        datos_peor_del = list(reversed(datos_peor)) # Peor caso es eliminar hojas primero

        
        # 1. BST Peor Caso (Datos ordenados)
        if N <= 50000: # Omitir N > 50k para BST Peor Caso
            print("Midiendo: BST Peor Caso...")
            t_ins, t_bus, t_del = medir_rendimiento(ArbolBST, datos_peor, datos_peor, datos_peor_del)
            resultados["BST_Peor_Ins"].append(t_ins)
            resultados["BST_Peor_Bus"].append(t_bus)
            resultados["BST_Peor_Del"].append(t_del)
            print(f"  -> Ins={t_ins:.4f}s, Bus={t_bus:.4f}s, Del={t_del:.4f}s")
        else:
            print("Omitiendo: BST Peor Caso (N > 50k es demasiado lento)")
            resultados["BST_Peor_Ins"].append(float('inf'))
            resultados["BST_Peor_Bus"].append(float('inf'))
            resultados["BST_Peor_Del"].append(float('inf'))

        # 2. BST Caso Promedio (Datos aleatorios)
        print("Midiendo: BST Promedio...")
        t_ins, t_bus, t_del = medir_rendimiento(ArbolBST, datos_prom, datos_prom, datos_prom_shuffled_del)
        resultados["BST_Prom_Ins"].append(t_ins)
        resultados["BST_Prom_Bus"].append(t_bus)
        resultados["BST_Prom_Del"].append(t_del)
        print(f"  -> Ins={t_ins:.4f}s, Bus={t_bus:.4f}s, Del={t_del:.4f}s")
        
        # 3. AVL Caso Promedio (Datos aleatorios)
        print("Midiendo: AVL Promedio...")
        t_ins, t_bus, t_del = medir_rendimiento(ArbolAVL, datos_prom, datos_prom, datos_prom_shuffled_del)
        resultados["AVL_Prom_Ins"].append(t_ins)
        resultados["AVL_Prom_Bus"].append(t_bus)
        resultados["AVL_Prom_Del"].append(t_del)
        print(f"  -> Ins={t_ins:.4f}s, Bus={t_bus:.4f}s, Del={t_del:.4f}s")

        # 4. AVL Peor Caso (Datos ordenados - se auto-balanceará)
        print("Midiendo: AVL Peor Caso (Datos ordenados)...")
        t_ins, t_bus, t_del = medir_rendimiento(ArbolAVL, datos_peor, datos_peor, datos_peor_del)
        resultados["AVL_Peor_Ins"].append(t_ins)
        resultados["AVL_Peor_Bus"].append(t_bus)
        resultados["AVL_Peor_Del"].append(t_del)
        print(f"  -> Ins={t_ins:.4f}s, Bus={t_bus:.4f}s, Del={t_del:.4f}s")

    print("\nPruebas finalizadas.")
    
    # --- 4.3. Visualización de Resultados ---
    print("Generando gráficas...")

    N_vals = np.array(resultados["N"])
    
    # Datos de Inserción
    bst_peor_ins = np.array(resultados["BST_Peor_Ins"])
    bst_prom_ins = np.array(resultados["BST_Prom_Ins"])
    avl_prom_ins = np.array(resultados["AVL_Prom_Ins"]) # <-- DATO QUE FALTABA
    avl_peor_ins = np.array(resultados["AVL_Peor_Ins"])
    
    # Datos de Búsqueda
    bst_peor_bus = np.array(resultados["BST_Peor_Bus"])
    bst_prom_bus = np.array(resultados["BST_Prom_Bus"])
    avl_prom_bus = np.array(resultados["AVL_Prom_Bus"]) # <-- DATO QUE FALTABA
    avl_peor_bus = np.array(resultados["AVL_Peor_Bus"])
    
    # Datos de Eliminación
    bst_peor_del = np.array(resultados["BST_Peor_Del"])
    bst_prom_del = np.array(resultados["BST_Prom_Del"])
    avl_prom_del = np.array(resultados["AVL_Prom_Del"]) # <-- DATO QUE FALTABA
    avl_peor_del = np.array(resultados["AVL_Peor_Del"])
    
    # Reemplazar 'inf' por 'NaN' para que matplotlib los ignore
    bst_peor_ins[bst_peor_ins == float('inf')] = np.nan
    bst_peor_bus[bst_peor_bus == float('inf')] = np.nan
    bst_peor_del[bst_peor_del == float('inf')] = np.nan

    # --- Crear 3 subplots ---
    plt.figure(figsize=(21, 7)) # Figura más ancha

    # --- Gráfica de Tiempos de Inserción ---
    plt.subplot(1, 3, 1)
    plt.plot(N_vals, bst_peor_ins, 'r-o', label='BST Peor Caso ($O(N^2)$)')
    plt.plot(N_vals, bst_prom_ins, 'g-^', label='BST Promedio ($O(N \log N)$)')
    plt.plot(N_vals, avl_prom_ins, 'c-x', label='AVL Promedio ($O(N \log N)$)') # <-- LÍNEA AÑADIDA
    plt.plot(N_vals, avl_peor_ins, 'b-s', label='AVL Peor Caso ($O(N \log N)$)')
    plt.title('Rendimiento de Inserción (Construcción)')
    plt.xlabel('Tamaño (N)')
    plt.ylabel('Tiempo (segundos)')
    plt.legend()
    plt.grid(True, which="both")
    plt.xscale('log') 
    plt.yscale('log')

    # --- Gráfica de Tiempos de Búsqueda ---
    plt.subplot(1, 3, 2)
    plt.plot(N_vals, bst_peor_bus, 'r-o', label='BST Peor Caso ($O(N^2)$)')
    plt.plot(N_vals, bst_prom_bus, 'g-^', label='BST Promedio ($O(N \log N)$)')
    plt.plot(N_vals, avl_prom_bus, 'c-x', label='AVL Promedio ($O(N \log N)$)') # <-- LÍNEA AÑADIDA
    plt.plot(N_vals, avl_peor_bus, 'b-s', label='AVL Peor Caso ($O(N \log N)$)')
    plt.title('Rendimiento de Búsqueda (N elementos)')
    plt.xlabel('Tamaño (N)')
    plt.ylabel('Tiempo (segundos)')
    plt.legend()
    plt.grid(True, which="both")
    plt.xscale('log')
    plt.yscale('log')

    # --- Gráfica de Tiempos de Eliminación ---
    plt.subplot(1, 3, 3)
    plt.plot(N_vals, bst_peor_del, 'r-o', label='BST Peor Caso ($O(N^2)$)')
    plt.plot(N_vals, bst_prom_del, 'g-^', label='BST Promedio ($O(N \log N)$)')
    plt.plot(N_vals, avl_prom_del, 'c-x', label='AVL Promedio ($O(N \log N)$)') # <-- LÍNEA AÑADIDA
    plt.plot(N_vals, avl_peor_del, 'b-s', label='AVL Peor Caso ($O(N \log N)$)')
    plt.title('Rendimiento de Eliminación (N elementos)')
    plt.xlabel('Tamaño (N)')
    plt.ylabel('Tiempo (segundos)')
    plt.legend()
    plt.grid(True, which="both")
    plt.xscale('log')
    plt.yscale('log')
    
    # --- Título General y Mostrar ---
    plt.suptitle('Comparativa de Rendimiento BST vs. AVL (Escala Log-Log)', fontsize=16)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Ajustar para el super-título
    
    # Guardar la figura en lugar de mostrarla
    plt.savefig("bst_vs_avl_performance_completo_corregido.png")
    print("\nGráficas guardadas como 'bst_vs_avl_performance_completo_corregido.png'")