import flet as ft

from .catalog import BG, BORDER, DARK, GREEN, MUTED, PRODUCTS, PURPLE, WHITE, price_text
from .account import show_account
from .components import (
    build_benefits,
    build_category_section,
    build_discount_banner,
    build_footer,
    build_header,
    build_hero_banner,
    build_newest_products,
    build_product_card,
)
from .dialogs import show_cart, show_favorites


def main(page: ft.Page):
    page.title = "NOVA SHOP | فروشگاه لوازم دیجیتال"
    page.bgcolor = BG
    page.rtl = True
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO
    page.theme = ft.Theme(
        font_family="Vazirmatn",
        color_scheme=ft.ColorScheme(primary=PURPLE, surface=WHITE),
    )
    page.fonts = {"Vazirmatn": "Vazirmatn-Medium.ttf"}

    cart = {}
    favorites = set()
    account_session = {}
    selected_category = "همه محصولات"
    search_value = ""

    cart_count = ft.Text("۰", color=WHITE, size=11, weight=ft.FontWeight.BOLD)
    status_message = ft.Text("", color=GREEN, size=12)
    product_area = ft.ResponsiveRow(spacing=12, run_spacing=14)

    def update_cart_count():
        cart_count.value = str(sum(cart.values()))
        page.update()

    def refresh_products():
        filtered_products = PRODUCTS
        if selected_category != "همه محصولات":
            if selected_category == "لوازم جانبی":
                filtered_products = [
                    product
                    for product in filtered_products
                    if product["category"] in ("هدفون", "ساعت هوشمند")
                ]
            else:
                filtered_products = [
                    product
                    for product in filtered_products
                    if product["category"] == selected_category
                ]
        if search_value:
            filtered_products = [
                product
                for product in filtered_products
                if search_value.casefold() in product["name"].casefold()
            ]

        product_area.controls = [
            build_product_card(
                product,
                product["id"] in favorites,
                lambda event, item=product: add_to_cart(item),
                lambda event, item=product: toggle_favorite(item),
            )
            for product in filtered_products
        ]
        page.update()

    def add_to_cart(product):
        product_id = product["id"]
        cart[product_id] = cart.get(product_id, 0) + 1
        update_cart_count()
        status_message.value = f"{product['name']} به سبد خرید اضافه شد."
        page.update()

    def toggle_favorite(product):
        product_id = product["id"]
        if product_id in favorites:
            favorites.remove(product_id)
        else:
            favorites.add(product_id)
        refresh_products()

    def search_products(value):
        nonlocal search_value
        search_value = (value or "").strip()
        refresh_products()

    search_field = ft.TextField(
        hint_text="جستجو در محصولات...",
        prefix_icon=ft.Icons.SEARCH,
        height=48,
        text_size=13,
        text_style=ft.TextStyle(color="#000000"),
        hint_style=ft.TextStyle(color="#000000"),
        border_radius=12,
        bgcolor="#F6F6FC",
        border_color=BORDER,
        focused_border_color=PURPLE,
        expand=True,
        on_change=lambda event: search_products(event.control.value),
    )

    def select_category(category):
        nonlocal selected_category
        selected_category = category
        refresh_products()

    def show_current_cart(event=None):
        show_cart(page, cart, update_cart_count)

    def show_current_favorites(event=None):
        show_favorites(page, favorites)

    async def show_current_account(event=None):
        await show_account(page, account_session)

    def browse_products(event=None):
        search_products("")

    page.add(
        ft.Column(
            controls=[
                build_header(
                    page,
                    search_field,
                    cart_count,
                    show_current_favorites,
                    show_current_cart,
                    search_products,
                    show_current_account,
                ),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            build_hero_banner(page, browse_products),
                            build_category_section(select_category),
                            build_benefits(),
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        "محصولات پرفروش",
                                        size=20,
                                        weight=ft.FontWeight.BOLD,
                                        color=DARK,
                                    ),
                                    ft.TextButton(
                                        "مشاهده همه ←",
                                        on_click=browse_products,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            product_area,
                            status_message,
                            build_discount_banner(),
                            ft.Text(
                                "جدیدترین محصولات",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=DARK,
                            ),
                            build_newest_products(),
                        ],
                        spacing=18,
                    ),
                    padding=16,
                ),
                build_footer(),
            ],
            spacing=0,
        )
    )
    refresh_products()
