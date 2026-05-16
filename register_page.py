# register_page.py
import flet as ft
from database import register_new_user

def create_register_screen(page: ft.Page, on_success_callback):
    """Строит продвинутый мобильный экран регистрации JiJi."""

    def check_password_strength(e):
        pwd = password_input.value
        if len(pwd) == 0:
            strength_text.value = ""
        elif len(pwd) < 6:
            strength_text.value = "❌ Слишком короткий (мин. 6 симв.)"
            strength_text.color = "red"
        else:
            strength_text.value = "✅ Надежный крипто-ключ"
            strength_text.color = "green"
        page.update()

    def validate_and_submit(e):
        name = name_input.value.strip()
        password = password_input.value
        is_agreed = agreement_checkbox.value

        if not name or name.isdigit() or len(name) < 3:
            info_label.value = "⚠️ Никнейм должен быть буквами (от 3 симв.)!"
            info_label.color = "red"
            page.update()
            return

        if len(password) < 6:
            info_label.value = "⚠️ Пароль должен быть не менее 6 символов!"
            info_label.color = "red"
            page.update()
            return

        if not is_agreed:
            info_label.value = "⚠️ Вы должны принять условия соглашения!"
            info_label.color = "red"
            page.update()
            return

        if not register_new_user(name):
            info_label.value = "❌ Этот никнейм уже занят в системе JiJi!"
            info_label.color = "red"
            page.update()
            return

        # Если проверки пройдены, передаем имя в main.py
        on_success_callback(name)

    # Виджеты интерфейса
    logo = ft.Icon(name=ft.icons.SHIELD_ROUNDED, color=ft.colors.BLUE, size=75)
    title_label = ft.Text("Создать аккаунт JiJi", size=26, weight=ft.FontWeight.BOLD)
    desc_label = ft.Text("Добро пожаловать в мессенджер нового поколения", size=12, color="grey")

    name_input = ft.TextField(
        label="Никнейм пользователя",
        hint_text="Например, alex_developer",
        width=320,
        border_radius=10,
        prefix_icon=ft.icons.PERSON_OUTLINE
    )

    password_input = ft.TextField(
        label="Пароль",
        hint_text="Придумайте сложный пароль",
        password=True,
        can_reveal_password=True,
        width=320,
        border_radius=10,
        prefix_icon=ft.icons.LOCK_OUTLINE,
        on_change=check_password_strength
    )

    strength_text = ft.Text("", size=11, italic=True)
    
    agreement_checkbox = ft.Checkbox(
        label="Я согласен с условиями конфиденциальности",
        value=False
    )

    submit_btn = ft.ElevatedButton(
        text="Зарегистрироваться 🚀",
        width=320,
        height=48,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
        on_click=validate_and_submit
    )

    info_label = ft.Text("", size=13, weight=ft.FontWeight.BOLD)

    # Собираем форму во фрейм-карточку
    form_card = ft.Container(
        content=ft.Column(
            controls=[
                name_input,
                ft.Divider(height=10, color="transparent"),
                password_input,
                strength_text,
                ft.Divider(height=5, color="transparent"),
                agreement_checkbox
            ],
            horizontal_alignment=ft.CrossAxisAlignment.START
        ),
        padding=10
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                logo, title_label, desc_label,
                ft.Divider(height=20, color="transparent"),
                form_card,
                submit_btn,
                info_label
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER
        ),
        alignment=ft.alignment.center,
        expand=True
    )