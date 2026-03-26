import tkinter as tk
from tkinter import messagebox
import math

#cambio prueba git
# -------- FUNCIONES --------
historial = []


def obtener_numeros():
    try:
        nums = []
        for entry in entradas:
            if entry.get() != "":
                nums.append(float(entry.get()))
        if not nums:
            raise ValueError
        return nums
    except:
        messagebox.showerror("Error", "Ingresá números válidos")
        return None


def guardar_historial(operacion, resultado):
    texto = f"{operacion} = {resultado}"
    historial.append(texto)
    lista_historial.insert(tk.END, texto)


# -------- OPERACIONES BÁSICAS --------
def suma():
    nums = obtener_numeros()
    if nums:
        res = sum(nums)
        resultado.set(res)
        guardar_historial(" + ".join(map(str, nums)), res)


def resta():
    nums = obtener_numeros()
    if nums:
        res = nums[0]
        for n in nums[1:]:
            res -= n
        resultado.set(res)
        guardar_historial(" - ".join(map(str, nums)), res)


def multiplicacion():
    nums = obtener_numeros()
    if nums:
        res = 1
        for n in nums:
            res *= n
        resultado.set(res)
        guardar_historial(" * ".join(map(str, nums)), res)


def promedio():
    nums = obtener_numeros()
    if nums:
        res = sum(nums) / len(nums)
        resultado.set(res)
        guardar_historial("prom(" + ",".join(map(str, nums)) + ")", res)


def mayor():
    nums = obtener_numeros()
    if nums:
        res = max(nums)
        resultado.set(res)
        guardar_historial("max(" + ",".join(map(str, nums)) + ")", res)


# -------- FUNCIONES CIENTÍFICAS --------
def raiz():
    nums = obtener_numeros()
    if nums:
        res = math.sqrt(nums[0])
        resultado.set(res)
        guardar_historial(f"√{nums[0]}", res)


def potencia():
    nums = obtener_numeros()
    if len(nums) >= 2:
        res = nums[0] ** nums[1]
        resultado.set(res)
        guardar_historial(f"{nums[0]}^{nums[1]}", res)


def seno():
    nums = obtener_numeros()
    if nums:
        res = math.sin(nums[0])
        resultado.set(res)
        guardar_historial(f"sin({nums[0]})", res)


def coseno():
    nums = obtener_numeros()
    if nums:
        res = math.cos(nums[0])
        resultado.set(res)
        guardar_historial(f"cos({nums[0]})", res)


def logaritmo():
    nums = obtener_numeros()
    if nums:
        res = math.log(nums[0])
        resultado.set(res)
        guardar_historial(f"log({nums[0]})", res)


# -------- LIMPIAR --------
def limpiar():
    for entry in entradas:
        entry.delete(0, tk.END)
    resultado.set("")


# -------- INTERFAZ --------
ventana = tk.Tk()
ventana.title("Calculadora Pro MAX")
ventana.geometry("500x600")
ventana.config(bg="#f2f2f2")


# Título
titulo = tk.Label(ventana, text="Calculadora Científica", font=("Arial", 18, "bold"), bg="#f2f2f2")
titulo.pack(pady=10)


# Inputs
frame_inputs = tk.Frame(ventana, bg="#f2f2f2")
frame_inputs.pack()


entradas = []
for i in range(5):
    entry = tk.Entry(frame_inputs, font=("Arial", 12), justify="center")
    entry.grid(row=i, column=0, padx=10, pady=5)
    entradas.append(entry)


# Botones
frame_botones = tk.Frame(ventana, bg="#f2f2f2")
frame_botones.pack(pady=10)


# Básicos
tk.Button(frame_botones, text="Suma", width=12, command=suma).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame_botones, text="Resta", width=12, command=resta).grid(row=0, column=1, padx=5, pady=5)


tk.Button(frame_botones, text="Multiplicar", width=12, command=multiplicacion).grid(row=1, column=0, padx=5, pady=5)
tk.Button(frame_botones, text="Promedio", width=12, command=promedio).grid(row=1, column=1, padx=5, pady=5)


tk.Button(frame_botones, text="Mayor", width=26, command=mayor).grid(row=2, column=0, columnspan=2, pady=5)


# Científicos
tk.Button(frame_botones, text="Raíz √", width=12, command=raiz).grid(row=3, column=0, padx=5, pady=5)
tk.Button(frame_botones, text="Potencia ^", width=12, command=potencia).grid(row=3, column=1, padx=5, pady=5)


tk.Button(frame_botones, text="Seno", width=12, command=seno).grid(row=4, column=0, padx=5, pady=5)
tk.Button(frame_botones, text="Coseno", width=12, command=coseno).grid(row=4, column=1, padx=5, pady=5)


tk.Button(frame_botones, text="Log", width=26, command=logaritmo).grid(row=5, column=0, columnspan=2, pady=5)


# Limpiar
tk.Button(frame_botones, text="Limpiar", width=26, command=limpiar, bg="#ffcccc").grid(row=6, column=0, columnspan=2, pady=5)


# Resultado
resultado = tk.StringVar()
label_resultado = tk.Label(ventana, textvariable=resultado, font=("Arial", 16, "bold"), bg="#f2f2f2", fg="blue")
label_resultado.pack(pady=10)


# Historial
frame_historial = tk.Frame(ventana)
frame_historial.pack(pady=10, fill="both", expand=True)


tk.Label(frame_historial, text="Historial", font=("Arial", 12, "bold")).pack()


lista_historial = tk.Listbox(frame_historial)
lista_historial.pack(fill="both", expand=True, padx=10, pady=5)


# Ejecutar
ventana.mainloop()
# Ejecutar