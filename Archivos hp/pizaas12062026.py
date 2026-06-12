import tkinter as tk
from tkinter import ttk, messagebox

# -------------------------
# DATOS
# -------------------------
PIZZAS = {
    "Margarita": 25,
    "Pepperoni": 30,
    "Hawaiana": 32,
    "4 Quesos": 35,
    "Vegetariana": 28,
    "Suprema": 40
}

# -------------------------
# FUNCIONES
# -------------------------
def agregar_pizza():
    pizza = combo_pizza.get()

    if pizza == "":
        return

    cantidad = int(spin_cantidad.get())
    precio = PIZZAS[pizza]
    subtotal = precio * cantidad

    tabla.insert(
        "",
        "end",
        values=(pizza, cantidad, f"S/ {precio}", f"S/ {subtotal}")
    )

    actualizar_total()

def actualizar_total():
    total = 0

    for item in tabla.get_children():
        subtotal = tabla.item(item)["values"][3]
        subtotal = float(str(subtotal).replace("S/ ", ""))
        total += subtotal

    lbl_total.config(text=f"TOTAL: S/ {total:.2f}")

def eliminar_item():
    seleccionado = tabla.selection()

    if seleccionado:
        tabla.delete(seleccionado)
        actualizar_total()

def confirmar_pedido():

    cliente = txt_cliente.get()

    if cliente == "":
        messagebox.showwarning(
            "Aviso",
            "Ingrese el nombre del cliente."
        )
        return

    if len(tabla.get_children()) == 0:
        messagebox.showwarning(
            "Aviso",
            "No hay productos en el pedido."
        )
        return

    total = lbl_total.cget("text")

    messagebox.showinfo(
        "Pedido Registrado",
        f"Cliente: {cliente}\n{total}\n\nPedido enviado a cocina 🍕"
    )

# -------------------------
# VENTANA
# -------------------------
root = tk.Tk()
root.title("ANGELINO'S PIZZERIA")
root.geometry("1000x600")
root.configure(bg="#f4f4f4")

# -------------------------
# CABECERA
# -------------------------
header = tk.Frame(root, bg="#C62828", height=70)
header.pack(fill="x")

titulo = tk.Label(
    header,
    text="🍕 ANGELINO'S PIZZERIA  - SISTEMA DE PEDIDOS",
    bg="#C62828",
    fg="white",
    font=("Segoe UI", 20, "bold")
)
titulo.pack(pady=15)

# -------------------------
# CONTENEDOR PRINCIPAL
# -------------------------
main = tk.Frame(root, bg="#f4f4f4")
main.pack(fill="both", expand=True)

# -------------------------
# PANEL IZQUIERDO
# -------------------------
left = tk.Frame(main, bg="white", width=280)
left.pack(side="left", fill="y", padx=10, pady=10)

tk.Label(
    left,
    text="Datos del Cliente",
    bg="white",
    font=("Segoe UI", 14, "bold")
).pack(pady=10)

txt_cliente = tk.Entry(
    left,
    font=("Segoe UI", 12)
)
txt_cliente.pack(padx=20, fill="x")

tk.Label(
    left,
    text="Seleccionar Pizza",
    bg="white",
    font=("Segoe UI", 12)
).pack(pady=15)

combo_pizza = ttk.Combobox(
    left,
    values=list(PIZZAS.keys()),
    state="readonly"
)
combo_pizza.pack(padx=20, fill="x")

tk.Label(
    left,
    text="Cantidad",
    bg="white"
).pack(pady=10)

spin_cantidad = tk.Spinbox(
    left,
    from_=1,
    to=20,
    width=10
)
spin_cantidad.pack()

btn_agregar = tk.Button(
    left,
    text="➕ Agregar al Pedido",
    bg="#2E7D32",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    command=agregar_pizza
)
btn_agregar.pack(pady=20)

# -------------------------
# PANEL DERECHO
# -------------------------
right = tk.Frame(main, bg="white")
right.pack(
    side="right",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

tk.Label(
    right,
    text="Carrito de Compras",
    bg="white",
    font=("Segoe UI", 14, "bold")
).pack(pady=10)

# TABLA
columnas = (
    "Pizza",
    "Cantidad",
    "Precio",
    "Subtotal"
)

tabla = ttk.Treeview(
    right,
    columns=columnas,
    show="headings",
    height=12
)

for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, anchor="center")

tabla.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

# BOTONES
frame_btn = tk.Frame(right, bg="white")
frame_btn.pack(fill="x")

btn_eliminar = tk.Button(
    frame_btn,
    text="🗑 Eliminar",
    bg="#D32F2F",
    fg="white",
    command=eliminar_item
)

btn_eliminar.pack(
    side="left",
    padx=10,
    pady=10
)

lbl_total = tk.Label(
    frame_btn,
    text="TOTAL: S/ 0.00",
    bg="white",
    fg="#2E7D32",
    font=("Segoe UI", 16, "bold")
)

lbl_total.pack(side="right", padx=20)

# CONFIRMAR
btn_confirmar = tk.Button(
    root,
    text="✅ Confirmar Pedido",
    bg="#1565C0",
    fg="white",
    font=("Segoe UI", 13, "bold"),
    height=2,
    command=confirmar_pedido
)

btn_confirmar.pack(
    fill="x",
    padx=20,
    pady=10
)

root.mainloop()