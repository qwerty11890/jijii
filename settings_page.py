# settings_page.py
import flet as ft

def create_settings_screen(page: ft.Page, on_logout_callback):
    """Строит детальный экран конфигурации приложения."""

    volume_lbl = ft.Text("Громкость уведомлений: 70%", size=13)
    cache_lbl = ft.Text("Использовано памяти под кэш: 14.2 МБ", size=13)

    def on_slider_change(e):
        volume_lbl.value = f"Громкость уведомлений: {int(e.control.value * 100)}%"
        page.update()

    def clear_cache_click(e):
        cache_lbl.value = "✨ Кэш приложения полностью очищен!"
        clear_btn.text = "Очищено"
        clear_btn.disabled = True
        clear_btn.bgcolor = "green"
        page.update()

    # Слайдер звука
    volume_slider = ft.Slider(
        min=0, max=1, value=0.7, 
        divisions=10, 
        on_change=on_slider_change,
        active_color="blue"
    )

    clear_btn = ft.ElevatedButton(
        text="🗑️ Очистить кэш", 
        bgcolor="red700", 
        color="white",
        on_click=clear_cache_click,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8))
    )

    settings_layout = ft.Column([
        ft.Row([ft.Icon(ft.icons.SETTINGS, color="blue"), ft.Text("Параметры JiJi", size=20, weight=ft.FontWeight.BOLD)], spacing=10),
        ft.Divider(height=20),
        
        # Чекбоксы уведомлений
        ft.Checkbox(label="Разрешить push-уведомления", value=True),
        ft.Checkbox(label="Звуковые сигналы в чатах", value=True),
        ft.Divider(height=10, color="transparent"),
        
        # Звуковой слайдер
        volume_lbl,
        volume_slider,
        ft.Divider(height=10, color="transparent"),
        
        # Память
        cache_lbl,
        ft.Container(content=clear_btn, margin=ft.margin.only(top=5)),
        ft.Divider(height=20),
        
        # Кнопка выхода
        ft.ElevatedButton(
            text="🚪 Выйти из аккаунта", 
            color="white", 
            bgcolor=ft.colors.GREY_900,
            width=250,
            height=42,
            on_click=lambda e: on_logout_callback()
        ),
        
        ft.Divider(height=20, color="transparent"),
        ft.Text("JiJi Messenger v1.0.0 (Mobile)\nСоздано разработчиком на Python 🚀", size=11, color="grey", text_align=ft.TextAlign.CENTER)
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10)

    return ft.Container(content=settings_layout, padding=15, expand=True)