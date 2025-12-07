import flet as ft

def main(page: ft.Page):
    # Configurar página
    page.title = "Finanzas Pro"
    page.padding = 30
    page.bgcolor = "#f8f9fa"
    
    # Variables
    notas = []
    transacciones = []
    
    # ===== FUNCIONES =====
    def agregar_nota(e):
        if input_nota.value.strip():
            notas.append(input_nota.value.strip())
            input_nota.value = ""
            actualizar_notas()
            page.update()
    
    def actualizar_notas():
        contenedor_notas.controls.clear()
        for i, nota in enumerate(notas, 1):
            contenedor_notas.controls.append(
                ft.Card(
                    content=ft.Container(
                        content=ft.ListTile(
                            leading=ft.Icon(name="note", color="#4361ee"),
                            title=ft.Text(f"Nota #{i}", weight="bold", size=14),
                            subtitle=ft.Text(nota),
                            trailing=ft.IconButton(
                                icon="delete",
                                icon_color="red",
                                on_click=lambda e, idx=i-1: eliminar_nota(idx)
                            )
                        ),
                        padding=10
                    ),
                    elevation=2,
                    margin=5
                )
            )
    
    def eliminar_nota(idx):
        if 0 <= idx < len(notas):
            notas.pop(idx)
            actualizar_notas()
            page.update()
    
    def agregar_transaccion(e):
        if (input_desc.value.strip() and 
            input_monto.value.strip() and 
            dropdown_tipo.value):
            
            try:
                monto = float(input_monto.value)
                trans = {
                    "desc": input_desc.value.strip(),
                    "monto": monto,
                    "tipo": dropdown_tipo.value,
                    "categoria": dropdown_cat.value
                }
                transacciones.append(trans)
                
                input_desc.value = ""
                input_monto.value = ""
                actualizar_transacciones()
                actualizar_resumen()
                page.update()
            except:
                pass
    
    def actualizar_transacciones():
        tabla_trans.rows.clear()
        for t in transacciones[-5:]:
            color = "#2ecc71" if t["tipo"] == "ingreso" else "#e74c3c"
            icono = "arrow_upward" if t["tipo"] == "ingreso" else "arrow_downward"
            
            tabla_trans.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Icon(name=icono, color=color)),
                        ft.DataCell(ft.Text(t["desc"])),
                        ft.DataCell(ft.Text(t["categoria"])),
                        ft.DataCell(ft.Text(f"${t['monto']:,.2f}", color=color, weight="bold")),
                    ]
                )
            )
    
    def actualizar_resumen():
        ingresos = sum(t["monto"] for t in transacciones if t["tipo"] == "ingreso")
        gastos = sum(t["monto"] for t in transacciones if t["tipo"] == "gasto")
        saldo = ingresos - gastos
        
        tarjeta_ingresos.content = ft.Container(
            content=ft.Column([
                ft.Icon(name="trending_up", size=40, color="#2ecc71"),
                ft.Text("INGRESOS", size=12, color="#7f8c8d"),
                ft.Text(f"${ingresos:,.2f}", size=28, weight="bold", color="#2ecc71")
            ], horizontal_alignment="center", spacing=5),
            padding=20
        )
        
        tarjeta_gastos.content = ft.Container(
            content=ft.Column([
                ft.Icon(name="trending_down", size=40, color="#e74c3c"),
                ft.Text("GASTOS", size=12, color="#7f8c8d"),
                ft.Text(f"${gastos:,.2f}", size=28, weight="bold", color="#e74c3c")
            ], horizontal_alignment="center", spacing=5),
            padding=20
        )
        
        tarjeta_saldo.content = ft.Container(
            content=ft.Column([
                ft.Icon(name="account_balance", size=40, color="#3498db"),
                ft.Text("SALDO", size=12, color="#7f8c8d"),
                ft.Text(f"${saldo:,.2f}", size=28, weight="bold", color="#3498db")
            ], horizontal_alignment="center", spacing=5),
            padding=20
        )
    
    # ===== COMPONENTES DE ENTRADA =====
    
    input_nota = ft.TextField(
        label="Nueva nota o recordatorio...",
        hint_text="Ej: Pagar internet el día 15",
        expand=True,
        border_color="#4361ee"
    )
    
    input_desc = ft.TextField(
        label="Descripción",
        width=200,
        border_color="#4361ee"
    )
    
    input_monto = ft.TextField(
        label="Monto ($)",
        width=150,
        border_color="#4361ee",
        prefix_text="$"
    )
    
    dropdown_tipo = ft.Dropdown(
        label="Tipo",
        width=150,
        options=[
            ft.dropdown.Option("ingreso", "Ingreso"),
            ft.dropdown.Option("gasto", "Gasto"),
        ],
        value="gasto",
        border_color="#4361ee"
    )
    
    dropdown_cat = ft.Dropdown(
        label="Categoría",
        width=180,
        options=[
            ft.dropdown.Option("comida", "Comida"),
            ft.dropdown.Option("transporte", "Transporte"),
            ft.dropdown.Option("entretenimiento", "Entretenimiento"),
            ft.dropdown.Option("servicios", "Servicios"),
            ft.dropdown.Option("compras", "Compras"),
            ft.dropdown.Option("salud", "Salud"),
            ft.dropdown.Option("educacion", "Educación"),
            ft.dropdown.Option("otros", "Otros"),
        ],
        value="comida",
        border_color="#4361ee"
    )
    
    # ===== COMPONENTES VISUALES =====
    
    tarjeta_ingresos = ft.Card(
        content=ft.Container(
            content=ft.Column([
                ft.Icon(name="trending_up", size=40, color="#2ecc71"),
                ft.Text("INGRESOS", size=12, color="#7f8c8d"),
                ft.Text("$0.00", size=28, weight="bold", color="#2ecc71")
            ], horizontal_alignment="center", spacing=5),
            padding=20
        ),
        elevation=5,
        width=180
    )
    
    tarjeta_gastos = ft.Card(
        content=ft.Container(
            content=ft.Column([
                ft.Icon(name="trending_down", size=40, color="#e74c3c"),
                ft.Text("GASTOS", size=12, color="#7f8c8d"),
                ft.Text("$0.00", size=28, weight="bold", color="#e74c3c")
            ], horizontal_alignment="center", spacing=5),
            padding=20
        ),
        elevation=5,
        width=180
    )
    
    tarjeta_saldo = ft.Card(
        content=ft.Container(
            content=ft.Column([
                ft.Icon(name="account_balance", size=40, color="#3498db"),
                ft.Text("SALDO", size=12, color="#7f8c8d"),
                ft.Text("$0.00", size=28, weight="bold", color="#3498db")
            ], horizontal_alignment="center", spacing=5),
            padding=20
        ),
        elevation=5,
        width=180
    )
    
    contenedor_notas = ft.Column(scroll="auto", height=200)
    
    tabla_trans = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Tipo", weight="bold")),
            ft.DataColumn(ft.Text("Descripción", weight="bold")),
            ft.DataColumn(ft.Text("Categoría", weight="bold")),
            ft.DataColumn(ft.Text("Monto", weight="bold")),
        ],
        width=700
    )
    
    # ===== LAYOUT PRINCIPAL =====
    
    header = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Icon(name="account_balance_wallet", size=40, color="#4361ee"),
                ft.Text("FINANZAS PRO", size=36, weight="bold", color="#4361ee")
            ], alignment="center"),
            ft.Text("Gestión completa de tus finanzas personales", 
                   size=16, color="#7f8c8d", text_align="center")
        ], horizontal_alignment="center"),
        padding=ft.padding.only(bottom=30)
    )
    
    seccion_dashboard = ft.Container(
        content=ft.Column([
            ft.Text("DASHBOARD RÁPIDO", size=20, weight="bold", color="#2c3e50"),
            ft.Row([tarjeta_ingresos, tarjeta_gastos, tarjeta_saldo], 
                  alignment="center", spacing=30)
        ], spacing=20),
        padding=20,
        bgcolor="white",
        border_radius=15
    )
    
    seccion_agregar = ft.Container(
        content=ft.Column([
            ft.Text("AGREGAR CONTENIDO", size=20, weight="bold", color="#2c3e50"),
            
            ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Text("Notas y Recordatorios", size=16, weight="bold", color="#4361ee"),
                        ft.Row([input_nota, 
                               ft.ElevatedButton("Agregar Nota", 
                                                icon="add",
                                                bgcolor="#4361ee",
                                                on_click=agregar_nota)]),
                        ft.Container(
                            content=contenedor_notas,
                            padding=10,
                            border=ft.border.all(1, "#e0e0e0"),
                            border_radius=10
                        )
                    ], spacing=15),
                    padding=20
                ),
                elevation=3
            ),
            
            ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Text("Nueva Transacción", size=16, weight="bold", color="#4361ee"),
                        ft.Row([input_desc, input_monto, dropdown_tipo, dropdown_cat]),
                        ft.ElevatedButton("Agregar Transacción",
                                         icon="add_circle",
                                         bgcolor="#2ecc71",
                                         on_click=agregar_transaccion,
                                         width=200)
                    ], spacing=15),
                    padding=20
                ),
                elevation=3
            )
        ], spacing=25),
        padding=20,
        bgcolor="white",
        border_radius=15
    )
    
    seccion_transacciones = ft.Container(
        content=ft.Column([
            ft.Text("TRANSACCIONES RECIENTES", size=20, weight="bold", color="#2c3e50"),
            ft.Container(
                content=tabla_trans,
                padding=15,
                border=ft.border.all(1, "#e0e0e0"),
                border_radius=10
            )
        ], spacing=15),
        padding=20,
        bgcolor="white",
        border_radius=15
    )
    
    footer = ft.Container(
        content=ft.Column([
            ft.Divider(height=1, color="#e0e0e0"),
            ft.Row([
                ft.Text(f"Total Transacciones: {len(transacciones)}", color="#7f8c8d"),
                ft.Text("Balance: $0.00", color="#7f8c8d"),
                ft.Text("Última actualización: Ahora", color="#7f8c8d")
            ], alignment="spaceBetween"),
            ft.Text("© 2024 Finanzas Pro | Versión 1.0", 
                   size=12, color="#95a5a6", text_align="center")
        ], spacing=10),
        padding=20
    )
    
    # ===== AGREGAR TODO =====
    page.add(
        header,
        seccion_dashboard,
        ft.Divider(height=30, color="transparent"),
        seccion_agregar,
        ft.Divider(height=30, color="transparent"),
        seccion_transacciones,
        ft.Divider(height=30, color="transparent"),
        footer
    )
    
    # Datos de ejemplo
    transacciones.extend([
        {"desc": "Salario mensual", "monto": 2500, "tipo": "ingreso", "categoria": "salario"},
        {"desc": "Supermercado", "monto": 150.50, "tipo": "gasto", "categoria": "comida"},
        {"desc": "Gasolina", "monto": 50, "tipo": "gasto", "categoria": "transporte"},
        {"desc": "Netflix", "monto": 15.99, "tipo": "gasto", "categoria": "entretenimiento"},
        {"desc": "Freelance diseño", "monto": 500, "tipo": "ingreso", "categoria": "otros"},
    ])
    
    notas.extend([
        "Pagar el internet el día 15 de cada mes",
        "Revisar estado de cuenta bancario los viernes",
        "Hacer presupuesto para vacaciones"
    ])
    
    actualizar_notas()
    actualizar_transacciones()
    actualizar_resumen()

if __name__ == "__main__":
    ft.app(target=main)
