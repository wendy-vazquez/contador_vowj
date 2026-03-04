import flet as ft

def main(page: ft.Page):
    page.title = "Contador Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    txt_numero = ft.TextField(
        value="0",
        text_align=ft.TextAlign.RIGHT,
        width=100
    )

    def sumar(e):
        txt_numero.value = str(int(txt_numero.value) + 1)
        page.update()

    def restar(e):
        txt_numero.value = str(int(txt_numero.value) - 1)
        page.update()

    btn_sumar = ft.ElevatedButton("+", on_click=sumar)
    btn_restar = ft.ElevatedButton("-", on_click=restar)

    # Agregar todo a la página
    page.add(
        ft.Row(
            controls=[btn_restar, txt_numero, btn_sumar],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

ft.app(target=main)
