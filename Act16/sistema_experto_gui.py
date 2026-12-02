import tkinter as tk
from tkinter import messagebox

# -------------------------------
# MOTOR DEL SISTEMA EXPERTO
# -------------------------------
def diagnostico(sintomas):
    sintomas = [s.strip().lower() for s in sintomas.split(",")]

    if "no enciende" in sintomas and "sin luz" in sintomas:
        return "🔧 Posible falla en la fuente de poder."

    if "pantalla azul" in sintomas:
        return "💻 Error del sistema operativo o memoria RAM."

    if "lento" in sintomas and "muchos programas" in sintomas:
        return "⚠️ El equipo está sobrecargado."

    if "no internet" in sintomas:
        return "🌐 Problema de red o router."

    if "ruido fuerte" in sintomas:
        return "🌀 Posible falla en ventilador o disco duro."

    return "❓ No se pudo identificar el problema."


# -------------------------------
# FUNCIÓN DEL BOTÓN
# -------------------------------
def analizar():
    entrada = texto_entrada.get()
    
    if entrada.strip() == "":
        messagebox.showwarning("Aviso", "Escribe al menos un síntoma")
        return

    resultado = diagnostico(entrada)
    etiqueta_resultado.config(text=resultado)


# -------------------------------
# INTERFAZ GRÁFICA
# -------------------------------
ventana = tk.Tk()
ventana.title("Sistema Experto - Diagnóstico de PC")
ventana.geometry("500x350")
ventana.config(bg="#1e1e2f")


# TÍTULO
titulo = tk.Label(
    ventana,
    text="🧠 Sistema Experto de Diagnóstico",
    font=("Arial", 16, "bold"),
    bg="#1e1e2f",
    fg="white"
)
titulo.pack(pady=20)


# INSTRUCCIÓN
instruccion = tk.Label(
    ventana,
    text="Escribe los síntomas separados por comas",
    font=("Arial", 11),
    bg="#1e1e2f",
    fg="lightgray"
)
instruccion.pack()


# CAJA DE TEXTO
texto_entrada = tk.Entry(ventana, width=50)
texto_entrada.pack(pady=10)


# BOTÓN
boton = tk.Button(
    ventana,
    text="🔍 Analizar",
    command=analizar,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 12, "bold")
)
boton.pack(pady=10)


# RESULTADO
etiqueta_resultado = tk.Label(
    ventana,
    text="Resultado aparecerá aquí",
    font=("Arial", 12),
    bg="#1e1e2f",
    fg="white",
    wraplength=400,
    justify="center"
)
etiqueta_resultado.pack(pady=20)


# INICIAR PROGRAMA
ventana.mainloop()