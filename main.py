import flet as ft
from control import ControladorFinanzas
from vista import crear_tarjeta

def main(page):
    page.title = "Finanzas App"
    page.padding = 30
    
    controlador = ControladorFinanzas()
    ingresos, gastos, saldo = controlador.obtener_resumen()
    
    page.add(
        ft.Text("FINANZAS APP", size=32, weight="bold"),
        ft.Divider(),
        ft.Row([
            crear_tarjeta("Ingresos", f"${ingresos:,.2f}", "green"),
            crear_tarjeta("Gastos", f"${gastos:,.2f}", "red"),
            crear_tarjeta("Saldo", f"${saldo:,.2f}", "blue")
        ], spacing=20),
        ft.Text("Transacciones:", size=20),
        ft.Column([
            ft.ListTile(
                title=ft.Text(t.descripcion),
                subtitle=ft.Text(f"${t.monto} - {t.categoria}"),
                leading=ft.Icon("arrow_upward" if t.tipo=="ingreso" else "arrow_downward")
            ) for t in controlador.transacciones
        ])
    )

ft.app(target=main)
