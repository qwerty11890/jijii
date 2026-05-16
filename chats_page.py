# chats_page.py
import flet as ft
from database import is_user_exists

def create_chats_screen(page: ft.Page):
    chat_histories = {}
    current_chat = {"name": ""}

    # Элементы диалога
    chat_title = ft.Text("", size=18, weight=ft.FontWeight.BOLD, color="blue")
    
    # Мобильный скролл-контейнер сообщений
    chat_messages_column = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=10)
    
    msg_input = ft.TextField(
        placeholder="Напишите сообщение...", 
        expand=True, 
        border_radius=12,
        height=45
    )

    def send_msg(e):
        text = msg_input.value.strip()
        if not text:
            return
        active_name = current_chat["name"]
        
        # Сохраняем и выводим
        chat_histories[active_name].append(f"Вы: {text}")
        
        # Создаем красивое облачко сообщения (Bubble)
        msg_bubble = ft.Container(
            content=ft.Text(f"Вы: {text}", size=14, color="white"),
            bgcolor=ft.colors.BLUE_700,
            padding=10,
            border_radius=ft.border_radius.only(top_left=12, top_right=12, bottom_left=12, bottom_right=0),
            alignment=ft.alignment.center_right,
            margin=ft.margin.only(left=50)
        )
        
        chat_messages_column.controls.append(msg_bubble)
        msg_input.value = ""
        page.update()

    def go_back(e):
        chat_view.visible = False
        welcome_view.visible = True
        page.update()

    def start_chat_click(e):
        friend_name = friend_input.value.strip()
        if not friend_name:
            return
            
        if not is_user_exists(friend_name):
            error_lbl.value = f"❌ Пользователь '{friend_name}' не найден в JiJi!"
            page.update()
            return
            
        error_lbl.value = ""
        current_chat["name"] = friend_name
        
        if friend_name not in chat_histories:
            chat_histories[friend_name] = [f"Система: Безопасное P2P соединение с {friend_name} установлено. 🔒"]
            
        chat_messages_column.controls.clear()
        for msg in chat_histories[friend_name]:
            # Разделяем системные сообщения от пользовательских
            is_sys = msg.startswith("Система:")
            chat_messages_column.controls.append(
                ft.Container(
                    content=ft.Text(msg, size=13, italic=is_sys, color="grey" if is_sys else "white"),
                    bgcolor=ft.colors.BLACK45 if is_sys else ft.colors.BLUE_GREY_700,
                    padding=10,
                    border_radius=8,
                    alignment=ft.alignment.center if is_sys else ft.alignment.center_left
                )
            )
            
        chat_title.value = f"💬 {friend_name}"
        friend_input.value = ""
        
        welcome_view.visible = False
        chat_view.visible = True
        page.update()

    # --- ЭКРАН 1: НАЧАЛЬНЫЙ ПУСТОЙ ЭКРАН ---
    friend_input = ft.TextField(
        label="Никнейм друга...", 
        width=280, 
        border_radius=12,
        prefix_icon=ft.icons.SEARCH
    )
    error_lbl = ft.Text("", size=12, color="red", weight=ft.FontWeight.BOLD)
    
    welcome_view = ft.Column(
        controls=[
            ft.Icon(name=ft.icons.MARK_CHAT_UNREAD_OUTLINED, size=70, color="grey"),
            ft.Text(
                "Здесь пока ничего нету.\nВведите имя вашего друга и напишите ему!", 
                size=15, 
                color="grey", 
                text_align=ft.TextAlign.CENTER,
                weight=ft.FontWeight.W_500
            ),
            ft.Divider(height=15, color="transparent"),
            friend_input,
            error_lbl,
            ft.ElevatedButton(
                text="➕ Начать чат", 
                on_click=start_chat_click, 
                width=180,
                height=40,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8))
            )
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        expand=True
    )

    # --- ЭКРАН 2: ОКНО ДИАЛОГА ---
    send_btn = ft.IconButton(icon=ft.icons.SEND_ROUNDED, icon_color="blue", icon_size=28, on_click=send_msg)
    msg_input.on_submit = send_msg

    chat_view = ft.Column(
        controls=[
            ft.Row([
                ft.Row([ft.IconButton(icon=ft.icons.ARROW_BACK_IOS_NEW_ROUNDED, icon_size=18, on_click=go_back), chat_title]),
                ft.Icon(ft.icons.MORE_VERT)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(
                content=chat_messages_column, 
                border=ft.border.all(1, ft.colors.GREY_800), 
                border_radius=12, 
                padding=12, 
                expand=True,
                bgcolor=ft.colors.BLACK26
            ),
            ft.Row([msg_input, send_btn], spacing=5)
        ],
        expand=True,
        visible=False
    )

    return ft.Container(content=ft.Stack([welcome_view, chat_view]), expand=True, padding=10)