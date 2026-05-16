# main.py
import flet as ft
import os

from register_page import create_register_screen
from chats_page import create_chats_screen
from profile_page import create_profile_screen
from settings_page import create_settings_screen

SESSION_FILE = "current_user.txt"

def main(page: ft.Page):
    page.title = "JiJi Messenger"
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    
    # Фиксируем габариты окна под экран смартфона на ПК для теста
    page.window_width = 390
    page.window_height = 700
    page.window_resizable = False

    def on_auth_success(username):
        with open(SESSION_FILE, "w", encoding="utf-8") as f:
            f.write(username)
        build_tabs_interface(username)

    def logout_user():
        if os.path.exists(SESSION_FILE):
            os.remove(SESSION_FILE)
        page.clean()
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.vertical_alignment = ft.MainAxisAlignment.CENTER
        page.add(create_register_screen(page, on_auth_success))
        page.update()

    def build_tabs_interface(username):
        page.clean()
        page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH
        page.vertical_alignment = ft.MainAxisAlignment.START

        app_bar = ft.AppBar(
            title=ft.Text("JiJi Messenger", weight=ft.FontWeight.BOLD, color="white"),
            bgcolor=ft.colors.BLUE_900,
            center_title=True
        )

        # Вызов экранов из других файлов
        profile_tab = create_profile_screen(page, username)
        chats_tab = create_chats_screen(page)
        settings_tab = create_settings_screen(page, on_logout_callback=logout_user)

        # Панель навигации в стиле мобильных приложений
        tabs = ft.Tabs(
            selected_index=1,  # Открываем вкладку Чаты по умолчанию
            animation_duration=250,
            tabs=[
                ft.Tab(text="👤 Профиль", content=profile_tab),
                ft.Tab(text="💬 Чаты", content=chats_tab),
                ft.Tab(text="⚙️ Опции", content=settings_tab),
            ],
            expand=True
        )

        page.add(app_bar, tabs)
        page.update()

    # --- АВТООПРЕДЕЛЕНИЕ СЕССИИ ПРИ ЗАПУСКЕ ---
    if os.path.exists(SESSION_FILE):
        with open(SESSION_FILE, "r", encoding="utf-8") as f:
            saved_name = f.read().strip()
        if saved_name:
            build_tabs_interface(saved_name)
        else:
            page.add(create_register_screen(page, on_auth_success))
    else:
        page.add(create_register_screen(page, on_auth_success))

    page.update()

if __name__ == "__main__":
    ft.app(target=main)