# profile_page.py
import flet as ft
import random
from datetime import datetime

def create_profile_screen(page: ft.Page, user_name):
    """Строит чистый адаптивный профиль JiJi для смартфонов."""
    
    user_id = random.randint(100000000, 999999999)
    current_date = datetime.now().strftime("%d.%m.%Y")
    
    bio_text = ft.Text("Пишу код на Python... 🚀", size=14, italic=True, color="grey")
    status_input = ft.TextField(placeholder="Изменить описание...", expand=True, height=42, border_radius=10)

    def update_status_click(e):
        if status_input.value.strip():
            bio_text.value = status_input.value.strip()
            status_input.value = ""
            page.update()

    # Аватарка (круг в стиле мессенджеров)
    avatar = ft.CircleAvatar(
        content=ft.Text("🧑‍💻", size=42), 
        radius=50,
        bgcolor=ft.colors.BLUE_GREY_800
    )
    
    name_lbl = ft.Text(user_name, size=24, weight=ft.FontWeight.BOLD)
    change_photo_btn = ft.TextButton("📸 Загрузить фото профиля", style=ft.ButtonStyle(color="blue"))

    # Сетка строки статуса
    status_row = ft.Row(
        controls=[
            status_input, 
            ft.IconButton(icon=ft.icons.CHECK_CIRCLE_ROUNDED, icon_color="blue", icon_size=32, on_click=update_status_click)
        ],
        alignment=ft.MainAxisAlignment.CENTER
    )

    # Карточка информации
    info_card = ft.Container(
        content=ft.Column([
            ft.Row([ft.Icon(ft.icons.INFO_OUTLINE, size=18), ft.Text("Информация об аккаунте", size=15, weight=ft.FontWeight.BOLD)], spacing=8),
            ft.Divider(height=10, color="grey"),
            ft.Text(f"🆔 JiJi ID: {user_id}", size=14),
            ft.Text(f"📅 Дата создания: {current_date}", size=14),
            ft.Text("🟢 Сеть: В сети", size=14, weight=ft.FontWeight.BOLD, color="green")
        ], spacing=8),
        bgcolor=ft.colors.SURFACE_VARIANT,
        border_radius=12,
        padding=18,
        margin=ft.margin.only(top=10)
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                avatar, 
                change_photo_btn, 
                name_lbl, 
                bio_text, 
                ft.Divider(height=15, color="transparent"), 
                status_row, 
                info_card
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=15,
        expand=True
    )