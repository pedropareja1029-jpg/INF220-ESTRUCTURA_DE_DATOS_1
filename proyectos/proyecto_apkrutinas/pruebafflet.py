
import flet as ft


def main(page: ft.Page):
    page.title = "Mi lista de tareas"
    page.padding = 20
    page.bgcolor = "#F4F6FA"

    titulo = ft.Text(
        "Mis tareas",
        size=30,
        weight=ft.FontWeight.BOLD,
        color="#202A44",
    )

    descripcion = ft.Text(
        "Organiza tu día de forma sencilla",
        size=15,
        color="#68738A",
    )

    tarea = ft.TextField(
        label="¿Qué necesitas hacer?",
        hint_text="Ej. Estudiar programación",
        border_radius=12,
        expand=True,
    )

    lista = ft.Column(spacing=10)

    def agregar_tarea(e):
        texto = tarea.value.strip() if tarea.value else ""

        if not texto:
            tarea.error_text = "Escribe una tarea primero"
            page.update()
            return

        tarea.error_text = None

        lista.controls.append(
            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Checkbox(),
                        ft.Text(texto, expand=True),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                bgcolor="#FFFFFF",
                padding=12,
                border_radius=12,
            )
        )

        tarea.value = ""
        page.update()

    boton = ft.Button(
        "Agregar tarea",
        icon=ft.Icons.ADD,
        on_click=agregar_tarea,
    )

    page.add(
        titulo,
        descripcion,
        ft.Row([tarea, boton]),
        ft.Divider(),
        lista,
    )


ft.run(main)

