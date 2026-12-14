import customtkinter as ctk
from tkinter import messagebox

# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

cuentas = {}

COLOR_FONDO = "#F4F7FB"
COLOR_MENU = "#172B4D"
COLOR_AZUL = "#2563EB"
COLOR_VERDE = "#16A34A"
COLOR_ROJO = "#DC2626"


# ==========================================
# VENTANA PRINCIPAL
# ==========================================

ventana = ctk.CTk()
ventana.title("Sistema Bancario")
ventana.geometry("1100x700")
ventana.minsize(900, 600)
ventana.configure(fg_color=COLOR_FONDO)

# Distribución principal
ventana.grid_columnconfigure(1, weight=1)
ventana.grid_rowconfigure(0, weight=1)


# ==========================================
# MENÚ LATERAL
# ==========================================

menu_lateral = ctk.CTkFrame(ventana, width=220, corner_radius=0, fg_color=COLOR_MENU)

menu_lateral.grid(row=0, column=0, sticky="nsew")
menu_lateral.grid_propagate(False)

titulo_menu = ctk.CTkLabel(
    menu_lateral,
    text="MI BANCO",
    font=("Arial", 24, "bold"),
    text_color="white"
)
titulo_menu.pack(pady=(35, 10))

subtitulo = ctk.CTkLabel(
    menu_lateral,
    text="Sistema de administración",
    font=("Arial", 11),
    text_color="#B8C7DC"
)
subtitulo.pack(pady=(0, 40))

# ==========================================
# CONTENEDOR PRINCIPAL
# ==========================================

contenido = ctk.CTkFrame(
    ventana,
    fg_color=COLOR_FONDO,
    corner_radius=0
)

contenido.grid(row=0, column=1, sticky="nsew", padx=25, pady=25)
contenido.grid_columnconfigure(0, weight=1)
contenido.grid_rowconfigure(1, weight=1)


# ==========================================
# FUNCIONES AUXILIARES
# ==========================================

def limpiar_contenido():
    for widget in contenido.winfo_children():
        widget.destroy()


def formato_moneda(cantidad):
    return f"${cantidad:,.2f}"


def actualizar_resumen():
    total_cuentas = len(cuentas)

    saldo_total = sum(
        datos["saldo"] for datos in cuentas.values()
    )

    return total_cuentas, saldo_total


# ==========================================
# PANTALLA PRINCIPAL
# ==========================================

def mostrar_inicio():

    limpiar_contenido()

    encabezado = ctk.CTkLabel(
        contenido,
        text="Panel principal",
        font=("Arial", 28, "bold"),
        text_color="#172B4D"
    )
    encabezado.grid(row=0, column=0, sticky="w", pady=(5, 25))

    # Tarjetas de información
    tarjetas = ctk.CTkFrame(
        contenido,
        fg_color="transparent"
    )
    tarjetas.grid(row=1, column=0, sticky="new")
    tarjetas.grid_columnconfigure((0, 1), weight=1)

    total_cuentas, saldo_total = actualizar_resumen()

    tarjeta1 = crear_tarjeta(
        tarjetas,
        "Cuentas registradas",
        str(total_cuentas),
        COLOR_AZUL
    )
    tarjeta1.grid(row=0, column=0, sticky="ew", padx=(0, 10))

    tarjeta2 = crear_tarjeta(
        tarjetas,
        "Saldo total",
        formato_moneda(saldo_total),
        COLOR_VERDE
    )
    tarjeta2.grid(row=0, column=1, sticky="ew", padx=(10, 0))

    # Tabla de cuentas
    titulo_tabla = ctk.CTkLabel(
        contenido,
        text="Cuentas bancarias",
        font=("Arial", 20, "bold"),
        text_color="#172B4D"
    )
    titulo_tabla.grid(
        row=2, column=0, sticky="w", pady=(30, 15)
    )

    tabla = ctk.CTkScrollableFrame(
        contenido,
        fg_color="white",
        corner_radius=12
    )
    tabla.grid(row=3, column=0, sticky="nsew")
    contenido.grid_rowconfigure(3, weight=1)

    tabla.grid_columnconfigure((0, 1, 2), weight=1)

    encabezados = ["Número de cuenta", "Titular", "Saldo"]

    for columna, texto in enumerate(encabezados):
        ctk.CTkLabel(
            tabla,
            text=texto,
            font=("Arial", 13, "bold"),
            text_color="#475569"
        ).grid(
            row=0,
            column=columna,
            padx=15,
            pady=15,
            sticky="w"
        )

    if not cuentas:
        ctk.CTkLabel(
            tabla,
            text="No hay cuentas registradas.",
            text_color="#64748B",
            font=("Arial", 14)
        ).grid(
            row=1,
            column=0,
            columnspan=3,
            pady=30
        )

    else:
        for fila, (numero, datos) in enumerate(cuentas.items(), start=1):

            ctk.CTkLabel(
                tabla,
                text=numero
            ).grid(row=fila, column=0, padx=15, pady=12, sticky="w")

            ctk.CTkLabel(
                tabla,
                text=datos["nombre"]
            ).grid(row=fila, column=1, padx=15, pady=12, sticky="w")

            ctk.CTkLabel(
                tabla,
                text=formato_moneda(datos["saldo"]),
                text_color=COLOR_VERDE,
                font=("Arial", 13, "bold")
            ).grid(row=fila, column=2, padx=15, pady=12, sticky="w")

def crear_tarjeta(contenedor, titulo, valor, color):

    tarjeta = ctk.CTkFrame(
        contenedor,
        fg_color="white",
        corner_radius=12,
        height=120
    )

    tarjeta.grid_propagate(False)

    ctk.CTkLabel(
        tarjeta,
        text=titulo,
        font=("Arial", 14),
        text_color="#64748B"
    ).pack(anchor="w", padx=20, pady=(20, 5))

    ctk.CTkLabel(
        tarjeta,
        text=valor,
        font=("Arial", 25, "bold"),
        text_color=color
    ).pack(anchor="w", padx=20)

    return tarjeta

# ==========================================
# AGREGAR CUENTA
# ==========================================

def mostrar_agregar_cuenta():

    limpiar_contenido()

    ctk.CTkLabel(
        contenido,
        text="Registrar nueva cuenta",
        font=("Arial", 28, "bold"),
        text_color="#172B4D"
    ).pack(anchor="w", pady=(5, 30))

    formulario = ctk.CTkFrame(
        contenido,
        fg_color="white",
        corner_radius=15
    )
    formulario.pack(fill="x", padx=5, pady=5)

    ctk.CTkLabel(
        formulario,
        text="Nombre del titular",
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=25, pady=(25, 5))

    entrada_nombre = ctk.CTkEntry(
        formulario,
        placeholder_text="Ingresa el nombre completo",
        height=40
    )
    entrada_nombre.pack(fill="x", padx=25)

    ctk.CTkLabel(
        formulario,
        text="Número de cuenta",
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=25, pady=(20, 5))

    entrada_numero = ctk.CTkEntry(
        formulario,
        placeholder_text="Ingresa el número de cuenta",
        height=40
    )
    entrada_numero.pack(fill="x", padx=25)

    def guardar_cuenta():

        nombre = entrada_nombre.get().strip()
        numero = entrada_numero.get().strip()

        if not nombre or not numero:
            messagebox.showwarning(
                "Campos obligatorios",
                "Completa todos los campos."
            )
            return

        if numero in cuentas:
            messagebox.showerror(
                "Cuenta existente",
                "¡Esa cuenta ya existe!"
            )
            return

        cuentas[numero] = {
            "nombre": nombre,
            "saldo": 0.0
        }

        messagebox.showinfo(
            "Registro exitoso",
            f"Cuenta agregada para {nombre}."
        )

        mostrar_inicio()

    ctk.CTkButton(
        formulario,
        text="Guardar cuenta",
        height=42,
        fg_color=COLOR_AZUL,
        command=guardar_cuenta
    ).pack(fill="x", padx=25, pady=30)

# ==========================================
# DEPOSITAR O RETIRAR
# ==========================================

def mostrar_operaciones():

    limpiar_contenido()

    ctk.CTkLabel(
        contenido,
        text="Operaciones bancarias",
        font=("Arial", 28, "bold"),
        text_color="#172B4D"
    ).pack(anchor="w", pady=(5, 30))

    formulario = ctk.CTkFrame(
        contenido,
        fg_color="white",
        corner_radius=15
    )
    formulario.pack(fill="x", padx=5)

    ctk.CTkLabel(
        formulario,
        text="Número de cuenta",
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=25, pady=(25, 5))

    entrada_numero = ctk.CTkEntry(
        formulario,
        placeholder_text="Número de cuenta",
        height=40
    )
    entrada_numero.pack(fill="x", padx=25)

    ctk.CTkLabel(
        formulario,
        text="Cantidad",
        font=("Arial", 14, "bold")
    ).pack(anchor="w", padx=25, pady=(20, 5))

    entrada_cantidad = ctk.CTkEntry(
        formulario,
        placeholder_text="Ejemplo: 500 o -200",
        height=40
    )
    entrada_cantidad.pack(fill="x", padx=25)

    etiqueta_saldo = ctk.CTkLabel(
        formulario,
        text="Saldo actual: --",
        font=("Arial", 15, "bold"),
        text_color=COLOR_VERDE
    )
    etiqueta_saldo.pack(anchor="w", padx=25, pady=20)

    def consultar_cuenta():

        numero = entrada_numero.get().strip()

        if numero not in cuentas:
            etiqueta_saldo.configure(
                text="Cuenta no encontrada",
                text_color=COLOR_ROJO
            )
            return

        saldo = cuentas[numero]["saldo"]

        etiqueta_saldo.configure(
            text=f"Saldo actual: {formato_moneda(saldo)}",
            text_color=COLOR_VERDE
        )

    def realizar_operacion():

        numero = entrada_numero.get().strip()

        if numero not in cuentas:
            messagebox.showerror(
                "Error",
                "¡Cuenta no encontrada!"
            )
            return

        try:
            cantidad = float(entrada_cantidad.get())

            if cantidad == 0:
                raise ValueError

            nuevo_saldo = cuentas[numero]["saldo"] + cantidad

            if nuevo_saldo < 0:
                messagebox.showwarning(
                    "Saldo insuficiente",
                    "No puedes retirar más dinero del disponible."
                )
                return

            cuentas[numero]["saldo"] = nuevo_saldo

            tipo = "Depósito" if cantidad > 0 else "Retiro"

            messagebox.showinfo(
                "Operación exitosa",
                f"{tipo} realizado correctamente.\n"
                f"Nuevo saldo: {formato_moneda(nuevo_saldo)}"
            )

            entrada_cantidad.delete(0, "end")
            consultar_cuenta()

        except ValueError:
            messagebox.showerror(
                "Cantidad inválida",
                "Ingresa una cantidad numérica diferente de cero."
            )

    ctk.CTkButton(
        formulario,
        text="Consultar saldo",
        fg_color="#475569",
        height=40,
        command=consultar_cuenta
    ).pack(fill="x", padx=25, pady=(0, 10))

    ctk.CTkButton(
        formulario,
        text="Realizar operación",
        fg_color=COLOR_AZUL,
        height=42,
        command=realizar_operacion
    ).pack(fill="x", padx=25, pady=(0, 30))


# ==========================================
# BOTONES DEL MENÚ
# ==========================================

def crear_boton_menu(texto, comando):

    boton = ctk.CTkButton(
        menu_lateral,
        text=texto,
        height=45,
        corner_radius=8,
        fg_color="transparent",
        hover_color="#29466D",
        text_color="white",
        anchor="w",
        font=("Arial", 14),
        command=comando
    )

    boton.pack(fill="x", padx=15, pady=6)


crear_boton_menu("⌂  Inicio", mostrar_inicio)
crear_boton_menu("+  Agregar cuenta", mostrar_agregar_cuenta)
crear_boton_menu("$  Operaciones", mostrar_operaciones)


# ==========================================
# CERRAR APLICACIÓN
# ==========================================

def salir():

    if messagebox.askyesno(
        "Salir",
        "¿Deseas cerrar el sistema bancario?"
    ):
        ventana.destroy()


ctk.CTkButton(
    menu_lateral,
    text="Salir",
    height=40,
    fg_color=COLOR_ROJO,
    hover_color="#B91C1C",
    command=salir
).pack(side="bottom", fill="x", padx=15, pady=25)


# ==========================================
# INICIAR APLICACIÓN
# ==========================================

mostrar_inicio()

ventana.mainloop()


# TRAKA DE LOS TRAKAS 

# TRAKA DE LOS TRAKAS 2