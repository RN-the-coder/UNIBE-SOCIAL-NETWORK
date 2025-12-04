"""
RED SOCIAL UNIBE - INTERFAZ GRÁFICA CON TKINTER
Version Completa y Funcional
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from collections import deque

# ==========================================================================
# CLASE DEL SISTEMA (BACKEND)
# ==========================================================================

class RedSocialGrafos:
    def __init__(self):
        self.grafo = {}
        self.solicitudes = {}

    def agregar_usuario(self, nombre):
        if nombre in self.grafo:
            return False, f"El usuario '{nombre}' ya existe."
        self.grafo[nombre] = set()
        self.solicitudes[nombre] = []
        return True, f"Usuario '{nombre}' registrado exitosamente."

    def _crear_arista(self, u1, u2):
        if u1 not in self.grafo or u2 not in self.grafo:
            return False, "Uno de los usuarios no existe."
        if u1 == u2:
            return False, "Un usuario no puede ser amigo de sí mismo."
        if u2 in self.grafo[u1]:
            return False, f"'{u1}' y '{u2}' ya son amigos."
        
        self.grafo[u1].add(u2)
        self.grafo[u2].add(u1)
        return True, f"Amistad creada: {u1} ↔ {u2}"

    def existe_usuario(self, nombre):
        return nombre in self.grafo
    
#Leonel
    def enviar_solicitud(self, emisor, receptor):
        if emisor not in self.grafo or receptor not in self.grafo:
            return False, "Uno de los usuarios no existe."
        if emisor == receptor:
            return False, "No puedes enviarte solicitud a ti mismo."
        if receptor in self.grafo[emisor]:
            return False, f"'{emisor}' y '{receptor}' ya son amigos."
        if emisor in self.solicitudes[receptor]:
            return False, f"Ya enviaste solicitud a '{receptor}'."
        
        self.solicitudes[receptor].append(emisor)
        return True, f"Solicitud enviada: {emisor} → {receptor}"

    def aceptar_solicitud(self, usuario, solicitante):
        if usuario not in self.grafo or solicitante not in self.grafo:
            return False, "Uno de los usuarios no existe."
        if solicitante not in self.solicitudes[usuario]:
            return False, f"'{solicitante}' no tiene solicitud pendiente."
        
        exito, msg = self._crear_arista(usuario, solicitante)
        if exito:
            self.solicitudes[usuario].remove(solicitante)
            return True, f"{usuario} y {solicitante} ahora son amigos."
        return False, msg

    def rechazar_solicitud(self, usuario, solicitante):
        if usuario not in self.grafo:
            return False, "El usuario no existe."
        if solicitante not in self.solicitudes[usuario]:
            return False, "No hay solicitud de este usuario."
        
        self.solicitudes[usuario].remove(solicitante)
        return True, f"Solicitud de {solicitante} rechazada."
#Victor
    def obtener_amigos_comun(self, u1, u2):
        if u1 not in self.grafo or u2 not in self.grafo:
            return set()
        return self.grafo[u1].intersection(self.grafo[u2])

    def grado_de_separacion_bfs(self, inicio, objetivo):
        if inicio not in self.grafo or objetivo not in self.grafo:
            return -1
        if inicio == objetivo:
            return 0
        
        cola = deque([(inicio, 0)])
        visitados = {inicio}
        
        while cola:
            usuario_actual, distancia = cola.popleft()
            if usuario_actual == objetivo:
                return distancia
            
            for amigo in self.grafo[usuario_actual]:
                if amigo not in visitados:
                    visitados.add(amigo)
                    cola.append((amigo, distancia + 1))
        
        return -1

    def obtener_todos_usuarios(self):
        return sorted(self.grafo.keys())

    def obtener_amigos(self, usuario):
        return sorted(self.grafo.get(usuario, set()))

    def obtener_solicitudes(self, usuario):
        return self.solicitudes.get(usuario, [])


# ==========================================================================
# INTERFAZ GRÁFICA CON TKINTER
# ==========================================================================
#Carmen
class RedSocialGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Red Social UNIBE - Sistema de Grafos")
        self.root.geometry("1100x700")
        self.root.configure(bg="#f0f2f5")
        
        # Sistema backend
        self.red = RedSocialGrafos()
        
        # Cargar datos de prueba
        self.cargar_datos_prueba()
        
        # Crear interfaz
        self.crear_interfaz()
        
        # Actualizar vista inicial
        self.actualizar_vista()

    def cargar_datos_prueba(self):
        """Cargar datos de prueba iniciales"""
        usuarios = ["Ana", "Beto", "Carla", "Daniel", "Elena"]
        for u in usuarios:
            self.red.agregar_usuario(u)
        
        self.red._crear_arista("Ana", "Beto")
        self.red._crear_arista("Beto", "Carla")
        self.red._crear_arista("Carla", "Daniel")

    def crear_interfaz(self):
        """Crear toda la interfaz"""
        # Header
        header = tk.Frame(self.root, bg="#1877f2", height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="🌐 RED SOCIAL UNIBE",
            font=("Arial", 22, "bold"),
            bg="#1877f2",
            fg="white"
        ).pack(pady=15)
        
        # Contenedor principal
        main_container = tk.Frame(self.root, bg="#f0f2f5")
        main_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Panel izquierdo (pestañas)
        left_panel = tk.Frame(main_container, bg="white")
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Notebook
        self.notebook = ttk.Notebook(left_panel)
        self.notebook.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Crear pestañas
        self.crear_pestana_usuarios()
        self.crear_pestana_solicitudes()
        self.crear_pestana_amigos()
        self.crear_pestana_bfs()
        
        # Panel derecho (estadísticas)
        self.crear_panel_estadisticas(main_container)

    def crear_pestana_usuarios(self):
        """Pestaña de usuarios"""
        frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(frame, text="  👤 Usuarios  ")
        
        # Título
        tk.Label(
            frame,
            text="Registrar Nuevo Usuario",
            font=("Arial", 16, "bold"),
            bg="white"
        ).pack(pady=20)
        
        # Input frame
        input_frame = tk.Frame(frame, bg="white")
        input_frame.pack(pady=10)
        
        tk.Label(
            input_frame,
            text="Nombre:",
            font=("Arial", 11),
            bg="white"
        ).grid(row=0, column=0, padx=10, pady=5)
        
        self.entry_nuevo_usuario = tk.Entry(
            input_frame,
            font=("Arial", 11),
            width=25
        )
        self.entry_nuevo_usuario.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Button(
            input_frame,
            text="➕ Registrar",
            font=("Arial", 11, "bold"),
            bg="#1877f2",
            fg="white",
            command=self.registrar_usuario,
            cursor="hand2",
            padx=20,
            pady=8
        ).grid(row=0, column=2, padx=10, pady=5)
        
        # Separador
        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=20, padx=20)
        
        # Lista de usuarios
        tk.Label(
            frame,
            text="Usuarios Registrados",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack(pady=10)
        
        list_frame = tk.Frame(frame, bg="white")
        list_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.listbox_usuarios = tk.Listbox(
            list_frame,
            font=("Arial", 10),
            yscrollcommand=scrollbar.set,
            height=15
        )
        self.listbox_usuarios.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox_usuarios.yview)

    def crear_pestana_solicitudes(self):
        """Pestaña de solicitudes"""
        frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(frame, text="  📤 Solicitudes  ")
        
        # Enviar solicitud
        tk.Label(
            frame,
            text="Enviar Solicitud de Amistad",
            font=("Arial", 15, "bold"),
            bg="white"
        ).pack(pady=15)
        
        input_frame1 = tk.Frame(frame, bg="white")
        input_frame1.pack(pady=10)
        
        tk.Label(input_frame1, text="De:", font=("Arial", 10), bg="white", width=8, anchor="e").grid(row=0, column=0, padx=5, pady=5)
        self.entry_emisor = tk.Entry(input_frame1, font=("Arial", 10), width=20)
        self.entry_emisor.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(input_frame1, text="Para:", font=("Arial", 10), bg="white", width=8, anchor="e").grid(row=1, column=0, padx=5, pady=5)
        self.entry_receptor = tk.Entry(input_frame1, font=("Arial", 10), width=20)
        self.entry_receptor.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Button(
            frame,
            text="📤 Enviar Solicitud",
            font=("Arial", 10, "bold"),
            bg="#42b72a",
            fg="white",
            command=self.enviar_solicitud,
            cursor="hand2",
            padx=15,
            pady=6
        ).pack(pady=10)
        
        # Separador
        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=15, padx=20)
        
        # Ver solicitudes
        tk.Label(
            frame,
            text="Mis Solicitudes Pendientes",
            font=("Arial", 15, "bold"),
            bg="white"
        ).pack(pady=10)
        
        input_frame2 = tk.Frame(frame, bg="white")
        input_frame2.pack(pady=10)
        
        tk.Label(input_frame2, text="Usuario:", font=("Arial", 10), bg="white").pack(side="left", padx=5)
        self.entry_ver_solicitudes = tk.Entry(input_frame2, font=("Arial", 10), width=18)
        self.entry_ver_solicitudes.pack(side="left", padx=5)
        
        tk.Button(
            input_frame2,
            text="🔍 Ver",
            font=("Arial", 9, "bold"),
            bg="#1877f2",
            fg="white",
            command=self.ver_solicitudes,
            cursor="hand2",
            padx=10,
            pady=4
        ).pack(side="left", padx=5)
        
        # Lista
        list_frame = tk.Frame(frame, bg="white")
        list_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.listbox_solicitudes = tk.Listbox(
            list_frame,
            font=("Arial", 10),
            yscrollcommand=scrollbar.set,
            height=8
        )
        self.listbox_solicitudes.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox_solicitudes.yview)
        
        # Botones
        btn_frame = tk.Frame(frame, bg="white")
        btn_frame.pack(pady=10)
        
        tk.Button(
            btn_frame,
            text="✅ Aceptar",
            font=("Arial", 9, "bold"),
            bg="#42b72a",
            fg="white",
            command=self.aceptar_solicitud,
            cursor="hand2",
            padx=15,
            pady=5
        ).pack(side="left", padx=5)
        
        tk.Button(
            btn_frame,
            text="❌ Rechazar",
            font=("Arial", 9, "bold"),
            bg="#e74c3c",
            fg="white",
            command=self.rechazar_solicitud,
            cursor="hand2",
            padx=15,
            pady=5
        ).pack(side="left", padx=5)

    def crear_pestana_amigos(self):
        """Pestaña de amigos"""
        frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(frame, text="  👥 Amigos  ")
        
        tk.Label(
            frame,
            text="Ver Lista de Amigos",
            font=("Arial", 16, "bold"),
            bg="white"
        ).pack(pady=20)
        
        input_frame = tk.Frame(frame, bg="white")
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Usuario:", font=("Arial", 11), bg="white").pack(side="left", padx=5)
        self.entry_ver_amigos = tk.Entry(input_frame, font=("Arial", 11), width=20)
        self.entry_ver_amigos.pack(side="left", padx=5)
        
        tk.Button(
            input_frame,
            text="🔍 Ver Amigos",
            font=("Arial", 10, "bold"),
            bg="#1877f2",
            fg="white",
            command=self.ver_amigos,
            cursor="hand2",
            padx=15,
            pady=5
        ).pack(side="left", padx=5)
        
        # Lista
        list_frame = tk.Frame(frame, bg="white")
        list_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.listbox_amigos = tk.Listbox(
            list_frame,
            font=("Arial", 10),
            yscrollcommand=scrollbar.set,
            height=18
        )
        self.listbox_amigos.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox_amigos.yview)

    def crear_pestana_bfs(self):
        """Pestaña BFS"""
        frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(frame, text="  🔍 BFS  ")
        
        # Amigos en común
        tk.Label(
            frame,
            text="🤝 Amigos en Común",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack(pady=15)
        
        comun_frame = tk.Frame(frame, bg="white")
        comun_frame.pack(pady=5)
        
        tk.Label(comun_frame, text="Usuario 1:", font=("Arial", 10), bg="white", width=10).grid(row=0, column=0, padx=5, pady=3)
        self.entry_comun_u1 = tk.Entry(comun_frame, font=("Arial", 10), width=15)
        self.entry_comun_u1.grid(row=0, column=1, padx=5, pady=3)
        
        tk.Label(comun_frame, text="Usuario 2:", font=("Arial", 10), bg="white", width=10).grid(row=1, column=0, padx=5, pady=3)
        self.entry_comun_u2 = tk.Entry(comun_frame, font=("Arial", 10), width=15)
        self.entry_comun_u2.grid(row=1, column=1, padx=5, pady=3)
        
        tk.Button(
            frame,
            text="🔍 Buscar",
            font=("Arial", 10, "bold"),
            bg="#1877f2",
            fg="white",
            command=self.buscar_amigos_comunes,
            cursor="hand2",
            padx=20,
            pady=5
        ).pack(pady=8)
        
        # Separador
        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=15, padx=20)
        
        # BFS
        tk.Label(
            frame,
            text="📏 Grados de Separación (BFS)",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack(pady=10)
        
        bfs_frame = tk.Frame(frame, bg="white")
        bfs_frame.pack(pady=5)
        
        tk.Label(bfs_frame, text="Origen:", font=("Arial", 10), bg="white", width=10).grid(row=0, column=0, padx=5, pady=3)
        self.entry_bfs_origen = tk.Entry(bfs_frame, font=("Arial", 10), width=15)
        self.entry_bfs_origen.grid(row=0, column=1, padx=5, pady=3)
        
        tk.Label(bfs_frame, text="Destino:", font=("Arial", 10), bg="white", width=10).grid(row=1, column=0, padx=5, pady=3)
        self.entry_bfs_destino = tk.Entry(bfs_frame, font=("Arial", 10), width=15)
        self.entry_bfs_destino.grid(row=1, column=1, padx=5, pady=3)
        
        tk.Button(
            frame,
            text="🔍 Calcular",
            font=("Arial", 10, "bold"),
            bg="#42b72a",
            fg="white",
            command=self.calcular_bfs,
            cursor="hand2",
            padx=20,
            pady=5
        ).pack(pady=8)
        
        # Resultados
        tk.Label(
            frame,
            text="Resultados:",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(pady=(15, 5))
        
        text_frame = tk.Frame(frame, bg="white")
        text_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        self.text_resultados = scrolledtext.ScrolledText(
            text_frame,
            font=("Arial", 9),
            height=10,
            wrap=tk.WORD
        )
        self.text_resultados.pack(fill="both", expand=True)

    def crear_panel_estadisticas(self, parent):
        """Panel lateral con estadísticas"""
        panel = tk.Frame(parent, bg="white", width=250)
        panel.pack(side="right", fill="y")
        panel.pack_propagate(False)
        
        tk.Label(
            panel,
            text="📊 Estadísticas",
            font=("Arial", 16, "bold"),
            bg="white"
        ).pack(pady=20)
        
        # Stats
        stats_frame = tk.Frame(panel, bg="white")
        stats_frame.pack(fill="x", padx=15, pady=10)
        
        self.label_usuarios = tk.Label(
            stats_frame,
            text="👥 Usuarios: 0",
            font=("Arial", 11),
            bg="white",
            anchor="w"
        )
        self.label_usuarios.pack(fill="x", pady=5)
        
        self.label_amistades = tk.Label(
            stats_frame,
            text="🤝 Amistades: 0",
            font=("Arial", 11),
            bg="white",
            anchor="w"
        )
        self.label_amistades.pack(fill="x", pady=5)
        
        self.label_solicitudes = tk.Label(
            stats_frame,
            text="📬 Solicitudes: 0",
            font=("Arial", 11),
            bg="white",
            anchor="w"
        )
        self.label_solicitudes.pack(fill="x", pady=5)
        
        # Botón actualizar
        tk.Button(
            panel,
            text="🔄 Actualizar",
            font=("Arial", 11, "bold"),
            bg="#1877f2",
            fg="white",
            command=self.actualizar_vista,
            cursor="hand2",
            padx=20,
            pady=8
        ).pack(pady=20)
        
        # Créditos
        tk.Label(
            panel,
            text="\nDesarrollado por:\n\n• Ronald\n• Leonel\n• Víctor\n• Carmen",
            font=("Arial", 9),
            bg="white",
            fg="gray",
            justify="center"
        ).pack(side="bottom", pady=20)

    # ==========================================================================
    # FUNCIONES DE ACCIÓN
    # ==========================================================================

    def registrar_usuario(self):
        nombre = self.entry_nuevo_usuario.get().strip()
        if not nombre:
            messagebox.showwarning("Advertencia", "Ingresa un nombre")
            return
        
        exito, msg = self.red.agregar_usuario(nombre)
        if exito:
            messagebox.showinfo("Éxito", msg)
            self.entry_nuevo_usuario.delete(0, tk.END)
            self.actualizar_vista()
        else:
            messagebox.showerror("Error", msg)

    def enviar_solicitud(self):
        emisor = self.entry_emisor.get().strip()
        receptor = self.entry_receptor.get().strip()
        
        if not emisor or not receptor:
            messagebox.showwarning("Advertencia", "Completa ambos campos")
            return
        
        exito, msg = self.red.enviar_solicitud(emisor, receptor)
        if exito:
            messagebox.showinfo("Éxito", msg)
            self.entry_emisor.delete(0, tk.END)
            self.entry_receptor.delete(0, tk.END)
            self.actualizar_vista()
        else:
            messagebox.showerror("Error", msg)

    def ver_solicitudes(self):
        usuario = self.entry_ver_solicitudes.get().strip()
        if not usuario:
            messagebox.showwarning("Advertencia", "Ingresa un usuario")
            return
        
        if not self.red.existe_usuario(usuario):
            messagebox.showerror("Error", f"'{usuario}' no existe")
            return
        
        solicitudes = self.red.obtener_solicitudes(usuario)
        self.listbox_solicitudes.delete(0, tk.END)
        
        if not solicitudes:
            self.listbox_solicitudes.insert(0, "No hay solicitudes")
        else:
            for sol in solicitudes:
                self.listbox_solicitudes.insert(tk.END, f"📩 {sol}")

    def aceptar_solicitud(self):
        usuario = self.entry_ver_solicitudes.get().strip()
        seleccion = self.listbox_solicitudes.curselection()
        
        if not usuario:
            messagebox.showwarning("Advertencia", "Ingresa un usuario")
            return
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona una solicitud")
            return
        
        texto = self.listbox_solicitudes.get(seleccion[0])
        if "📩" in texto:
            solicitante = texto.replace("📩 ", "").strip()
            exito, msg = self.red.aceptar_solicitud(usuario, solicitante)
            
            if exito:
                messagebox.showinfo("Éxito", msg)
                self.ver_solicitudes()
                self.actualizar_vista()
            else:
                messagebox.showerror("Error", msg)

    def rechazar_solicitud(self):
        usuario = self.entry_ver_solicitudes.get().strip()
        seleccion = self.listbox_solicitudes.curselection()
        
        if not usuario or not seleccion:
            messagebox.showwarning("Advertencia", "Completa los campos")
            return
        
        texto = self.listbox_solicitudes.get(seleccion[0])
        if "📩" in texto:
            solicitante = texto.replace("📩 ", "").strip()
            exito, msg = self.red.rechazar_solicitud(usuario, solicitante)
            
            if exito:
                messagebox.showinfo("Éxito", msg)
                self.ver_solicitudes()
                self.actualizar_vista()
            else:
                messagebox.showerror("Error", msg)

    def ver_amigos(self):
        usuario = self.entry_ver_amigos.get().strip()
        if not usuario:
            messagebox.showwarning("Advertencia", "Ingresa un usuario")
            return
        
        if not self.red.existe_usuario(usuario):
            messagebox.showerror("Error", f"'{usuario}' no existe")
            return
        
        amigos = self.red.obtener_amigos(usuario)
        self.listbox_amigos.delete(0, tk.END)
        
        if not amigos:
            self.listbox_amigos.insert(0, f"{usuario} no tiene amigos")
        else:
            self.listbox_amigos.insert(0, f"=== Amigos de {usuario} ===")
            for amigo in amigos:
                self.listbox_amigos.insert(tk.END, f"  👤 {amigo}")

    def buscar_amigos_comunes(self):
        u1 = self.entry_comun_u1.get().strip()
        u2 = self.entry_comun_u2.get().strip()
        
        if not u1 or not u2:
            messagebox.showwarning("Advertencia", "Completa ambos campos")
            return
        
        if not self.red.existe_usuario(u1) or not self.red.existe_usuario(u2):
            messagebox.showerror("Error", "Un usuario no existe")
            return
        
        comunes = self.red.obtener_amigos_comun(u1, u2)
        
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"🤝 AMIGOS EN COMÚN\n")
        self.text_resultados.insert(tk.END, f"Entre '{u1}' y '{u2}':\n\n")
        
        if comunes:
            for amigo in sorted(comunes):
                self.text_resultados.insert(tk.END, f"  👤 {amigo}\n")
            self.text_resultados.insert(tk.END, f"\nTotal: {len(comunes)}")
        else:
            self.text_resultados.insert(tk.END, "No tienen amigos en común")

    def calcular_bfs(self):
        origen = self.entry_bfs_origen.get().strip()
        destino = self.entry_bfs_destino.get().strip()
        
        if not origen or not destino:
            messagebox.showwarning("Advertencia", "Completa ambos campos")
            return
        
        if not self.red.existe_usuario(origen) or not self.red.existe_usuario(destino):
            messagebox.showerror("Error", "Un usuario no existe")
            return
        
        distancia = self.red.grado_de_separacion_bfs(origen, destino)
        
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"📏 GRADOS DE SEPARACIÓN\n")
        self.text_resultados.insert(tk.END, f"De '{origen}' a '{destino}':\n\n")
        
        if distancia == 0:
            self.text_resultados.insert(tk.END, "Son el mismo usuario")
        elif distancia == 1:
            self.text_resultados.insert(tk.END, f"✅ Amigos directos\nDistancia: {distancia} paso")
        elif distancia > 1:
            self.text_resultados.insert(tk.END, f"✅ Conexión encontrada\nDistancia: {distancia} pasos")
        else:
            self.text_resultados.insert(tk.END, f"❌ No hay conexión")

    def actualizar_vista(self):
        """Actualizar todo"""
        # Usuarios
        self.listbox_usuarios.delete(0, tk.END)
        usuarios = self.red.obtener_todos_usuarios()
        for u in usuarios:
            num = len(self.red.obtener_amigos(u))
            self.listbox_usuarios.insert(tk.END, f"👤 {u} ({num} amigos)")
        
        # Stats
        total_usuarios = len(usuarios)
        total_amistades = sum(len(self.red.grafo[u]) for u in usuarios) // 2
        total_solicitudes = sum(len(self.red.solicitudes[u]) for u in usuarios)
        
        self.label_usuarios.config(text=f"👥 Usuarios: {total_usuarios}")
        self.label_amistades.config(text=f"🤝 Amistades: {total_amistades}")
        self.label_solicitudes.config(text=f"📬 Solicitudes: {total_solicitudes}")


# ==========================================================================
# EJECUTAR LA APLICACIÓN
# ==========================================================================

def main():
    root = tk.Tk()
    app = RedSocialGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()