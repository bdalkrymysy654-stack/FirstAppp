import flet as ft

def main(page: ft.Page):
    page.title = "تطبيقي الأول"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    txt = ft.Text("مرحباً بك في تطبيق Flet!", size=26, weight=ft.FontWeight.BOLD)
    
    def button_clicked(e):
        txt.value = "تم الضغط على الزر بنجاح!"
        page.update()

    btn = ft.ElevatedButton("اضغط هنا", on_click=button_clicked)
    page.add(txt, btn)

ft.run(main)
