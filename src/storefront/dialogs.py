import flet as ft

from .catalog import DARK, MUTED, PRODUCTS, PURPLE, WHITE, price_text


def close_dialog(page):
    page.pop_dialog()
    page.update()


def show_cart(page, cart, update_cart_count):
    rows = []
    total = 0

    for product in PRODUCTS:
        product_id = product["id"]
        if product_id not in cart:
            continue

        quantity = cart[product_id]
        total += product["price"] * quantity

        def remove_item(_event, item_id=product_id):
            cart.pop(item_id, None)
            update_cart_count()
            close_dialog(page)
            show_cart(page, cart, update_cart_count)

        rows.append(
            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Image(
                            src=product["image"],
                            width=64,
                            height=64,
                            fit=ft.BoxFit.COVER,
                        ),
                        ft.Column(
                            controls=[
                                ft.Text(product["name"], size=12, color=WHITE),
                                ft.Text(price_text(product["price"]), size=11, color=DARK),
                                ft.Text(f"تعداد: {quantity}", size=11, color=MUTED),
                            ],
                            expand=True,
                            spacing=4,
                        ),
                        ft.IconButton(
                            icon=ft.Icons.DELETE_OUTLINE,
                            icon_color="#EF4444",
                            on_click=remove_item,
                        ),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=8,
                border_radius=10,
                bgcolor="#FAFAFD",
            )
        )

    if not rows:
        rows.append(ft.Text("سبد خرید شما خالی است.", color=MUTED, size=13))

    dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("سبد خرید شما"),
        content=ft.Container(
            content=ft.Column(
                controls=rows
                + [
                    ft.Divider(),
                    ft.Text(
                        f"مجموع: {price_text(total)}",
                        color=PURPLE,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO,
                spacing=10,
            ),
            width=420,
            height=340,
        ),
        actions=[
            ft.TextButton(
                "بستن",
                on_click=lambda _event: close_dialog(page),
            )
        ],
    )
    page.show_dialog(dialog)


def show_favorites(page, favorites):
    favorite_products = [product for product in PRODUCTS if product["id"] in favorites]
    controls = [
        ft.ListTile(
            leading=ft.Image(
                src=product["image"],
                width=48,
                height=48,
                fit=ft.BoxFit.COVER,
            ),
            title=ft.Text(product["name"], size=12),
            subtitle=ft.Text(price_text(product["price"]), color=PURPLE, size=11),
        )
        for product in favorite_products
    ]

    if not controls:
        controls = [
            ft.Text(
                "هنوز محصولی به علاقه‌مندی‌ها اضافه نکرده‌اید.",
                size=13,
                color=MUTED,
            )
        ]

    dialog = ft.AlertDialog(
        title=ft.Text("علاقه‌مندی‌های من"),
        content=ft.Column(controls=controls, tight=True, scroll=ft.ScrollMode.AUTO),
        actions=[
            ft.TextButton(
                "بستن",
                on_click=lambda _event: close_dialog(page),
            )
        ],
    )
    page.show_dialog(dialog)
