import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import os
from backnutri import (
    SistemaAutenticacion, 
    SistemaNutricionPro, 
    obtener_recetario_pro,
    obtener_rutinas_pro,
    calcular_macros_pro
)

# ========================================================================
# DISEÑO DE ALTA GAMA (Arquitectura Visual Elite)
# ========================================================================
C_VERDE_PRIME = "#1b4332"
C_VERDE_SOFT = "#2d6a4f"
C_HUESO = "#f8f9fa"
C_ACCENT = "#40916c"

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green")

auth = SistemaAutenticacion()
nutri = SistemaNutricionPro()

BASE = os.path.dirname(__file__)
IMG_FONDO = os.path.join(BASE, "nutrition_background.png")

# ========================================================================
# CLASE PRINCIPAL: NUTRI ELITE
# ========================================================================

class NutriEliteApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("NutriLife Elite - Clinical Management")
        self.geometry("1280x950")
        self.resizable(True, True)
        self.after(0, lambda: self.state('zoomed'))
        self.usuario = None
        self.mostrar_login()

    def limpiar(self):
        for w in self.winfo_children(): w.destroy()

    def render_header(self, tit, sub=""):
        for w in self.content.winfo_children(): w.destroy()
        f_h = ctk.CTkFrame(self.content, fg_color="transparent")
        f_h.pack(fill="x", pady=(30, 20), padx=40)
        ctk.CTkLabel(f_h, text=tit, font=("Outfit", 42, "bold"), text_color=C_VERDE_PRIME).pack(anchor="w")
        if sub: ctk.CTkLabel(f_h, text=sub, font=("Outfit", 18), text_color="gray").pack(anchor="w")
        ctk.CTkFrame(self.content, height=2, fg_color="#e0e0e0").pack(fill="x", padx=40, pady=(0, 20))

    def mostrar_login(self):
        self.limpiar()
        try:
            img = ctk.CTkImage(Image.open(IMG_FONDO), size=(1280, 950))
            ctk.CTkLabel(self, image=img, text="").place(x=0, y=0, relwidth=1, relheight=1)
        except: self.configure(fg_color=C_HUESO)

        card = ctk.CTkFrame(self, width=500, height=650, corner_radius=40, fg_color="white", border_width=2, border_color="#f0f0f0")
        card.place(relx=0.5, rely=0.5, anchor="center")
        ctk.CTkLabel(card, text="NutriLife Pro", font=("Outfit", 48, "bold"), text_color=C_VERDE_PRIME).pack(pady=(70, 10))
        self.e_u = ctk.CTkEntry(card, placeholder_text="Usuario", width=380, height=55, corner_radius=18); self.e_u.pack(pady=15)
        self.e_p = ctk.CTkEntry(card, placeholder_text="Contraseña", show="*", width=380, height=55, corner_radius=18); self.e_p.pack(pady=15)
        def login():
            u = auth.autenticar(self.e_u.get(), self.e_p.get())
            if u: self.usuario = u; self.mostrar_dashboard()
            else: messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
        ctk.CTkButton(card, text="INICIAR SESIÓN", command=login, width=380, height=60, corner_radius=18, fg_color=C_VERDE_PRIME, font=("Outfit", 18, "bold")).pack(pady=40)
        ctk.CTkButton(card, text="Registrar Paciente", command=self.mostrar_reg, fg_color="transparent", text_color="gray").pack()

    def mostrar_reg(self):
        self.limpiar()
        f = ctk.CTkFrame(self, width=480, height=580, corner_radius=30, fg_color="white")
        f.place(relx=0.5, rely=0.5, anchor="center")
        ctk.CTkLabel(f, text="Nuevo Paciente", font=("Outfit", 32, "bold")).pack(pady=50)
        u = ctk.CTkEntry(f, placeholder_text="Nombre", width=380, height=50); u.pack(pady=15)
        p = ctk.CTkEntry(f, placeholder_text="Contraseña", show="*", width=380, height=50); p.pack(pady=15)
        def save():
            if auth.registrar_usuario(u.get(), p.get()): self.mostrar_login()
            else: messagebox.showerror("Error", "Usuario ya existe")
        ctk.CTkButton(f, text="REGISTRAR", command=save, width=380, height=55, fg_color=C_VERDE_SOFT).pack(pady=35)
        ctk.CTkButton(f, text="Volver", command=self.mostrar_login, fg_color="transparent", text_color="gray").pack()

    def mostrar_dashboard(self):
        self.limpiar()
        sidebar = ctk.CTkFrame(self, width=320, corner_radius=0, fg_color=C_VERDE_PRIME)
        sidebar.pack(side="left", fill="y")
        ctk.CTkLabel(sidebar, text="NUTRILIFE", font=("Outfit", 36, "bold"), text_color="white").pack(pady=60)
        self.content = ctk.CTkFrame(self, corner_radius=40, fg_color=C_HUESO)
        self.content.pack(side="right", fill="both", expand=True, padx=30, pady=30)
        btn_st = {"width": 280, "height": 55, "corner_radius": 18, "font": ("Outfit", 16)}
        if self.usuario.rol == "paciente":
            ctk.CTkButton(sidebar, text="🏠 Mi Dashboard", command=self.view_home, **btn_st).pack(pady=10)
            ctk.CTkButton(sidebar, text="🍎 Diario Alimentos", command=self.view_diario, **btn_st).pack(pady=10)
            ctk.CTkButton(sidebar, text="📖 Recetario (10)", command=self.view_recetas, **btn_st).pack(pady=10)
            ctk.CTkButton(sidebar, text="🏋️ Rutinas (10)", command=self.view_rutinas, **btn_st).pack(pady=10)
            ctk.CTkButton(sidebar, text="🧮 Calculadora Nutri", command=self.view_calc, **btn_st).pack(pady=10)
            ctk.CTkButton(sidebar, text="📅 Agendar Cita", command=self.view_cita, **btn_st).pack(pady=10)
        else:
            ctk.CTkButton(sidebar, text="👥 Pacientes", command=self.view_admin_pacientes, **btn_st).pack(pady=10)
            ctk.CTkButton(sidebar, text="📅 Agenda Clínica", command=self.view_admin_agenda, **btn_st).pack(pady=10)
        ctk.CTkButton(sidebar, text="Salir", fg_color="#bc4749", command=self.mostrar_login, **btn_st).pack(side="bottom", pady=50)
        self.view_home()

    def view_home(self):
        self.render_header("Mi Estado de Salud", "Resumen integral de su bienestar hoy.")
        f_grid = ctk.CTkFrame(self.content, fg_color="transparent")
        f_grid.pack(fill="both", expand=True, padx=20)
        calc_h = nutri.obtener_historial(self.usuario.nombre, "calculos")
        last_imc = calc_h[-1]['imc'] if calc_h else "0.0"
        agua_h = nutri.obtener_historial(self.usuario.nombre, "agua")
        total_agua = agua_h[-1]['vasos'] if agua_h else 0
        c1 = ctk.CTkFrame(f_grid, corner_radius=30, fg_color="white", border_width=1, border_color="#eee")
        c1.place(relx=0.02, rely=0.05, relwidth=0.46, relheight=0.45)
        ctk.CTkLabel(c1, text="Índice de Masa Corporal", font=("Outfit", 20, "bold"), text_color="gray").pack(pady=20)
        ctk.CTkLabel(c1, text=str(last_imc), font=("Outfit", 82, "bold"), text_color=C_VERDE_SOFT).pack()
        c2 = ctk.CTkFrame(f_grid, corner_radius=30, fg_color="white", border_width=1, border_color="#eee")
        c2.place(relx=0.52, rely=0.05, relwidth=0.46, relheight=0.45)
        ctk.CTkLabel(c2, text="Hidratación Diaria", font=("Outfit", 20, "bold"), text_color="gray").pack(pady=20)
        ctk.CTkLabel(c2, text=f"{total_agua} 💧", font=("Outfit", 82, "bold"), text_color="#0077b6").pack()
        def up_w(): nutri.registrar_diario(self.usuario.nombre, "agua", {"vasos": int(total_agua)+1}); self.view_home()
        ctk.CTkButton(c2, text="+ Añadir Vaso", command=up_w, fg_color="#0077b6", corner_radius=15).pack(pady=10)

    def view_diario(self):
        self.render_header("Diario Alimentario")
        tabs = ctk.CTkTabview(self.content, corner_radius=20, fg_color="white")
        tabs.pack(fill="both", expand=True, padx=40, pady=20)
        tabs.add("Registrar"); tabs.add("Historial")
        f_in = tabs.tab("Registrar")
        e_f = ctk.CTkEntry(f_in, placeholder_text="Nombre de alimento", width=450, height=50); e_f.pack(pady=15)
        e_c = ctk.CTkEntry(f_in, placeholder_text="Calorías", width=450, height=50); e_c.pack(pady=15)
        def save(): nutri.registrar_diario(self.usuario.nombre, "comida", {"alimentos": e_f.get(), "calorias": e_c.get()}); self.view_diario()
        ctk.CTkButton(f_in, text="GUARDAR", command=save, fg_color=C_VERDE_SOFT, width=450, height=55).pack(pady=30)
        f_h = tabs.tab("Historial")
        cols = ("Fecha", "Comida", "Cal")
        t = ttk.Treeview(f_h, columns=cols, show="headings")
        for c in cols: t.heading(c, text=c)
        t.pack(fill="both", expand=True, padx=20, pady=20)
        for r in reversed(nutri.obtener_historial(self.usuario.nombre, "comida")): t.insert("", "end", values=(r['fecha'], r['alimentos'], r['calorias']))

    def view_recetas(self):
        self.render_header("Recetario Gourmet (10)", "Explicación detallada de ingredientes y elaboración.")
        scroll = ctk.CTkScrollableFrame(self.content, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=40)
        for r in obtener_recetario_pro():
            card = ctk.CTkFrame(scroll, corner_radius=30, fg_color="white", border_width=1, border_color="#eee")
            card.pack(fill="x", pady=20)
            try:
                img_path = os.path.join(BASE, r.imagen)
                img = ctk.CTkImage(Image.open(img_path), size=(900, 260))
                ctk.CTkLabel(card, image=img, text="").pack(pady=(0, 20))
            except: pass
            ctk.CTkLabel(card, text=r.nombre, font=("Outfit", 30, "bold"), text_color=C_VERDE_PRIME).pack(padx=30, anchor="w")
            ctk.CTkLabel(card, text=f"⏱ {r.tiempo} | Cal: {r.macros['cal']} | P:{r.macros['p']}g C:{r.macros['c']}g G:{r.macros['g']}g", font=("Outfit", 16, "bold"), text_color=C_ACCENT).pack(padx=30, anchor="w")
            ctk.CTkLabel(card, text="🛒 Ingredientes:", font=("Outfit", 18, "bold")).pack(padx=30, pady=(20, 5), anchor="w")
            ctk.CTkLabel(card, text="\n".join([f"• {i}" for i in r.ingredientes]), font=("Outfit", 15), wraplength=850, justify="left").pack(padx=30, anchor="w")
            ctk.CTkLabel(card, text="👨‍🍳 Elaboración Detallada:", font=("Outfit", 18, "bold")).pack(padx=30, pady=(20, 5), anchor="w")
            ctk.CTkLabel(card, text=r.elaboracion, font=("Outfit", 15), wraplength=850, justify="left").pack(padx=30, pady=(0, 30), anchor="w")

    def view_rutinas(self):
        self.render_header("Rutinas Fitness (10)", "Ejercicios técnicos con series y repeticiones.")
        scroll = ctk.CTkScrollableFrame(self.content, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=40)
        for r in obtener_rutinas_pro():
            card = ctk.CTkFrame(scroll, corner_radius=30, fg_color="white", border_width=1, border_color="#eee")
            card.pack(fill="x", pady=20)
            try:
                img_path = os.path.join(BASE, r.imagen)
                img = ctk.CTkImage(Image.open(img_path), size=(900, 260))
                ctk.CTkLabel(card, image=img, text="").pack(pady=(0, 20))
            except: pass
            ctk.CTkLabel(card, text=f"{r.nombre} - ({r.tipo})", font=("Outfit", 30, "bold"), text_color=C_VERDE_PRIME).pack(padx=30, anchor="w")
            ctk.CTkLabel(card, text=f"⚡ Intensidad: {r.intensidad} | ⏱ Duración: {r.duracion}", font=("Outfit", 16, "bold"), text_color=C_ACCENT).pack(padx=30, anchor="w")
            ctk.CTkLabel(card, text="📋 Programa de Ejercicios:", font=("Outfit", 18, "bold")).pack(padx=30, pady=(20, 5), anchor="w")
            for ej in r.ejercicios:
                ctk.CTkLabel(card, text=f"• {ej['ej']}: {ej['s']} series x {ej['r']}. Nota: {ej['n']}", font=("Outfit", 15), wraplength=850, justify="left").pack(padx=40, anchor="w", pady=2)
            ctk.CTkLabel(card, text="").pack(pady=10)

    def view_calc(self):
        self.render_header("Configurador de Plan")
        f = ctk.CTkFrame(self.content, corner_radius=35, fg_color="white", border_width=1); f.pack(pady=40, padx=40)
        ents = []
        for i, l in enumerate(["Peso (kg)", "Altura (cm)", "Edad"]):
            ctk.CTkLabel(f, text=l, font=("Outfit", 16)).grid(row=i, column=0, padx=40, pady=20)
            e = ctk.CTkEntry(f, width=250, height=45); e.grid(row=i, column=1, padx=40); ents.append(e)
        c_a = ctk.CTkComboBox(f, values=["Sedentario", "Moderado", "Activo"], width=250); c_a.grid(row=3, column=1, pady=20)
        c_o = ctk.CTkComboBox(f, values=["Mantener", "Perder peso", "Ganar masa"], width=250); c_o.grid(row=4, column=1, pady=20)
        def run():
            res = calcular_macros_pro(float(ents[0].get()), float(ents[1].get()), int(ents[2].get()), "Masculino", c_a.get(), c_o.get())
            nutri.guardar_calculo(self.usuario.nombre, {"peso": ents[0].get(), "altura": ents[1].get(), "edad": ents[2].get(), "actividad": c_a.get(), "objetivo": c_o.get(), "tmb": res['tmb'], "macros": f"P:{res['p']} C:{res['c']} G:{res['g']}"})
            messagebox.showinfo("Éxito", f"Calorías: {res['tmb']}\nMacros: P:{res['p']} C:{res['c']} G:{res['g']}")
            self.view_home()
        ctk.CTkButton(f, text="GENERAR PLAN", command=run, width=300, height=60, fg_color=C_VERDE_PRIME).grid(row=5, column=0, columnspan=2, pady=40)

    def view_cita(self):
        self.render_header("Agendar Cita")
        f = ctk.CTkFrame(self.content, corner_radius=25, fg_color="white", width=600); f.pack(pady=50)
        e_f = ctk.CTkEntry(f, placeholder_text="Fecha (DD/MM)", width=400, height=50); e_f.pack(pady=15, padx=60)
        e_h = ctk.CTkEntry(f, placeholder_text="Hora (HH:MM)", width=400, height=50); e_h.pack(pady=15)
        e_m = ctk.CTkEntry(f, placeholder_text="Motivo", width=400, height=50); e_m.pack(pady=15)
        def ok():
            nutri.registrar_diario(self.usuario.nombre, "consulta", {"f": e_f.get(), "h": e_h.get(), "m": e_m.get()})
            messagebox.showinfo("Listo", "Cita agendada correctamente.")
        ctk.CTkButton(f, text="CONFIRMAR", command=ok, fg_color=C_ACCENT, width=400, height=55).pack(pady=40)

    def view_admin_pacientes(self):
        self.render_header("Gestión de Pacientes")
        t = ttk.Treeview(self.content, columns=("Nombre", "Rol"), show="headings")
        t.heading("Nombre", text="Paciente"); t.heading("Rol", text="Tipo")
        t.pack(fill="both", expand=True, padx=40, pady=30)
        for u in auth.usuarios.values(): t.insert("", "end", values=(u.nombre, u.rol))

    def view_admin_agenda(self):
        self.render_header("Agenda Clínica")
        t = ttk.Treeview(self.content, columns=("Pac", "Fecha", "Hora", "Motivo"), show="headings")
        for c in ("Pac", "Fecha", "Hora", "Motivo"): t.heading(c, text=c)
        t.pack(fill="both", expand=True, padx=40, pady=30)
        for u_n in auth.usuarios.keys():
            for c in nutri.obtener_historial(u_n, "consulta"):
                t.insert("", "end", values=(u_n, c['f'], c['h'], c['m']))

if __name__ == "__main__":
    app = NutriEliteApp()
    app.mainloop()
