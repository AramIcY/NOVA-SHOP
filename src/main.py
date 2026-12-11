# import flet as ft


# def main(page:ft.Page):
#     page.bgcolor="#f5f3f3f3"
#     page.add(
#         ft.SafeArea(
#             content=ft.Row(
#                 spacing=10,
#                 controls=[
#                     ft.Container(
#                         bgcolor="#5B63E8",
#                         expand=True,
#                         border_radius=ft.BorderRadius.all(10),
#                         content=ft.Row(
#                             ft.Text("رسال رایگان برای خرید های بالای یک میلیون تومان",size=22,weight=ft.FontWeight.BOLD,),
#                             min_width=page.width,
                            
#                             height=40,
#                             alignment=ft.MainAxisAlignment.CENTER,
#                             wrap=True,
                            

#                         )
#                     )
#                 ]
#             )
#         )
#     )

# if __name__=="__main__":
#     ft.run(main)

import flet as ft

# NOVA SHOP - فروشگاه لوازم دیجیتال
# Compatible-style implementation for Flet 1.1.x

PURPLE = "#5B55E7"
DARK = "#171A2B"
BG = "#F7F7FC"
WHITE = "#FFFFFF"
MUTED = "#85859A"
GREEN = "#20A779"
BORDER = "#EAEAF3"

PRODUCTS = [
    {"id": 1, "name": "گوشی موبایل شیائومی Redmi Note 14", "price": 19990000, "old_price": 22990000, "rating": "4.8", "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500", "discount": "۱۳٪", "category": "موبایل"},
    {"id": 2, "name": "لپ‌تاپ ایسوس Vivobook 15", "price": 29990000, "old_price": 32990000, "rating": "4.7", "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500", "discount": "۹٪", "category": "لپ‌تاپ"},
    {"id": 3, "name": "ساعت هوشمند Galaxy Watch 7", "price": 14990000, "old_price": 16990000, "rating": "4.9", "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500", "discount": "۱۲٪", "category": "ساعت هوشمند"},
    {"id": 4, "name": "هدفون بلوتوثی AirPods Pro", "price": 8499000, "old_price": 9999000, "rating": "4.8", "image": "https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=500", "discount": "۱۵٪", "category": "هدفون"},
    {"id": 5, "name": "هدفون بی‌سیم حرفه‌ای", "price": 24990000, "old_price": 27990000, "rating": "4.6", "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500", "discount": "۱۰٪", "category": "هدفون"},
    {"id": 6, "name": "گوشی هوشمند سامسونگ", "price": 25990000, "old_price": 28990000, "rating": "4.9", "image": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500", "discount": "۱۰٪", "category": "موبایل"},
    {"id": 7, "name": "لپ‌تاپ لنوو IdeaPad Slim 3", "price": 27990000, "old_price": 30990000, "rating": "4.7", "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500", "discount": "۱۰٪", "category": "لپ‌تاپ"},
    {"id": 8, "name": "گوشی موبایل سامسونگ Galaxy A55", "price": 22990000, "old_price": 25990000, "rating": "4.8", "image": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=500", "discount": "۱۲٪", "category": "موبایل"},
]

CATEGORIES = [
    ("موبایل", ft.Icons.SMARTPHONE),
    ("لپ‌تاپ", ft.Icons.LAPTOP),
    ("هدفون", ft.Icons.HEADPHONES),
    ("ساعت هوشمند", ft.Icons.WATCH),
    ("لوازم جانبی", ft.Icons.DEVICES),
    ("همه محصولات", ft.Icons.GRID_VIEW),
]


def price_text(value):
    return f"{value: ,} تومان"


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
    selected_category = "همه محصولات"
    search_value = ""

    cart_count = ft.Text("۰", color=WHITE, size=11, weight=ft.FontWeight.BOLD)
    status_message = ft.Text("", color=GREEN, size=12)
    product_area = ft.ResponsiveRow(spacing=12, run_spacing=14)

    def update_cart_count():
        cart_count.value = str(sum(cart.values()))
        page.update()

    def close_dialog(dialog):
        page.pop_dialog()
        page.update()

    def show_cart(e=None):
        rows = []
        total = 0
        for product in PRODUCTS:
            pid = product["id"]
            if pid not in cart:
                continue
            qty = cart[pid]
            total += product["price"] * qty

            def remove_item(event, product_id=pid):
                cart.pop(product_id, None)
                update_cart_count()
                close_dialog(dialog)
                show_cart()

            rows.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Image(src=product["image"], width=64, height=64, fit=ft.BoxFit.COVER),
                            ft.Column(
                                controls=[
                                    ft.Text(product["name"], size=12, color=WHITE),
                                    ft.Text(price_text(product["price"]), size=11, color=DARK),
                                    ft.Text(f"تعداد: {qty}", size=11, color=MUTED),
                                ],
                                expand=True,
                                spacing=4,
                            ),
                            ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color="#EF4444", on_click=remove_item),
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
                    controls=rows + [
                        ft.Divider(),
                        ft.Text(f"مجموع: {price_text(total)}", color=PURPLE, weight=ft.FontWeight.BOLD),
                    ],
                    tight=True,
                    scroll=ft.ScrollMode.AUTO,
                    spacing=10,
                ),
                width=420,
                height=340,
            ),
            actions=[ft.TextButton("بستن", on_click=lambda event: close_dialog(dialog))],
        )
        page.show_dialog(dialog)

    def show_favorites(e=None):
        favorite_products = [p for p in PRODUCTS if p["id"] in favorites]
        controls = [
            ft.ListTile(
                leading=ft.Image(src=p["image"], width=48, height=48, fit=ft.BoxFit.COVER),
                title=ft.Text(p["name"], size=12),
                subtitle=ft.Text(price_text(p["price"]), color=PURPLE, size=11),
            )
            for p in favorite_products
        ]
        if not controls:
            controls = [ft.Text("هنوز محصولی به علاقه‌مندی‌ها اضافه نکرده‌اید.", size=13, color=MUTED)]
        dialog = ft.AlertDialog(
            title=ft.Text("علاقه‌مندی‌های من"),
            content=ft.Column(controls=controls, tight=True, scroll=ft.ScrollMode.AUTO),
            actions=[ft.TextButton("بستن", on_click=lambda event: close_dialog(dialog))],
        )
        page.show_dialog(dialog)

    def refresh_products():
        filtered = PRODUCTS
        if selected_category != "همه محصولات":
            if selected_category == "لوازم جانبی":
                filtered = [p for p in filtered if p["category"] in ("هدفون", "ساعت هوشمند")]
            else:
                filtered = [p for p in filtered if p["category"] == selected_category]
        if search_value:
            filtered = [p for p in filtered if search_value.casefold() in p["name"].casefold()]
        product_area.controls = [product_card(p) for p in filtered]
        page.update()

    def search_products(value):
        nonlocal search_value
        search_value = (value or "").strip()
        refresh_products()

    search_field = ft.TextField(
        hint_text="جستجو در محصولات...",
        prefix_icon=ft.Icons.SEARCH,
        height=48,
        text_size=13,
        border_radius=12,
        bgcolor="#F6F6FC",
        border_color=BORDER,
        focused_border_color=PURPLE,
        expand=True,
        on_change=lambda e: search_products(e.control.value),
    )

    def product_card(product):
        pid = product["id"]
        is_favorite = pid in favorites

        def add_to_cart(e):
            cart[pid] = cart.get(pid, 0) + 1
            update_cart_count()
            status_message.value = f"{product['name']} به سبد خرید اضافه شد."
            page.update()

        def toggle_favorite(e):
            if pid in favorites:
                favorites.remove(pid)
            else:
                favorites.add(pid)
            refresh_products()

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Container(
                                content=ft.Text(product["discount"] + " تخفیف", color=WHITE, size=10),
                                bgcolor="#EF4444",
                                padding=6,
                                border_radius=7,
                            ),
                            ft.IconButton(
                                icon=ft.Icons.FAVORITE if is_favorite else ft.Icons.FAVORITE_BORDER,
                                icon_color="#EF4444" if is_favorite else MUTED,
                                on_click=toggle_favorite,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Image(
                        src=product["image"],
                        width=350,
                        height=200,
                        border_radius=30,
                        fit=ft.BoxFit.COVER,
                        error_content=ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED, size=36, color=MUTED),
                    ),
                    ft.Text(
                        product["name"],
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=DARK,
                        max_lines=2,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.STAR, color="#F5A623", size=14),
                            ft.Text(product["rating"], size=11, color=MUTED),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Text(price_text(product["price"]), color=PURPLE, weight=ft.FontWeight.BOLD, size=12),
                    ft.Text(
                        price_text(product["old_price"]),
                        color=MUTED,
                        size=10,
                        style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH),
                    ),
                    ft.FilledButton(
                        "افزودن به سبد خرید",
                        color=WHITE,
                        icon=ft.Icons.ADD_SHOPPING_CART,
                        on_click=add_to_cart,
                        width=190,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
            ),
            bgcolor=WHITE,
            border_radius=14,
            padding=10,
            col={"xs": 6, "sm": 4, "md": 3},
        )

    def nav_item(label, icon):
        return ft.TextButton(
            content=ft.Row(
                controls=[ft.Icon(icon, size=16, color=PURPLE), ft.Text(label, color=DARK, size=12)],
                spacing=5,
            ),
            on_click=lambda e: search_products("" if label == "خانه" else label),
        )

    def header():
        logo = ft.Row(
            controls=[
                ft.Icon(ft.Icons.SHOPPING_BAG, color=PURPLE, size=30),
                ft.Text("NOVA SHOP", size=21, weight=ft.FontWeight.BOLD, color=DARK),
            ],
            spacing=7,
        )
        actions = ft.Row(
            controls=[
                ft.IconButton(icon=ft.Icons.PERSON_OUTLINE, tooltip="حساب کاربری"),
                ft.IconButton(icon=ft.Icons.FAVORITE_BORDER, tooltip="علاقه‌مندی‌ها", on_click=show_favorites),
                ft.Stack(
                    controls=[
                        ft.IconButton(icon=ft.Icons.SHOPPING_CART_OUTLINED, tooltip="سبد خرید", on_click=show_cart),
                        ft.Container(content=cart_count, bgcolor=PURPLE, padding=4, border_radius=20, right=0, top=0),
                    ]
                ),
            ],
            spacing=0,
        )
        return ft.Container(
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        content=ft.Text(
                            "ارسال رایگان برای خریدهای بالای یک میلیون تومان",
                            color=WHITE,
                            size=20,
                            text_align=ft.TextAlign.CENTER,
                            width=page.width
                            
                        ),

                        bgcolor=PURPLE,
                        padding=8,
                        border_radius=8,
                    ),
                    ft.Row(controls=[logo, search_field, actions], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                    ft.Row(
                        controls=[
                            nav_item("خانه", ft.Icons.HOME),
                            nav_item("موبایل", ft.Icons.SMARTPHONE),
                            nav_item("لپ‌تاپ", ft.Icons.LAPTOP),
                            nav_item("هدفون", ft.Icons.HEADPHONES),
                            nav_item("ساعت هوشمند", ft.Icons.WATCH),
                            nav_item("لوازم جانبی", ft.Icons.DEVICES),
                            nav_item("تماس با ما", ft.Icons.CONTACT_SUPPORT),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                        scroll=ft.ScrollMode.AUTO,
                    ),
                ],
                spacing=10,
            ),
            bgcolor=WHITE,
            padding=14,
        )

    def hero_banner():
        banner_width = page.width - 32
        return ft.Container(
            content=ft.Stack(
                width=banner_width,
                height=320,
                controls=[
                    ft.Image(
                        src="Y7zgwMFxMlj8qbyCJNwaGqWWDlx0O0CrGKctwH1a5q9LHEJP4K5NB_fYzU0lk-yubRqqilowvodCIq2_g7xCe6t5j4dmVVmco6CzeO4Wm4Fnxbq3ErWTMm3AZ2E3aj9FcgKKsFfTyhR3nb3rkQGV6lZZW6IsrlvKHPGy3vUc-ewk_MZfvz-WAB3AG9a1quwZ.jpg",
                        fit=ft.BoxFit.COVER,
                        width=banner_width,
                        height=320,
                    ),
                    ft.Container(
                        width=banner_width,
                        height=320,
                        bgcolor="#66000000",
                    ),
                    ft.Container(
                        width=banner_width,
                        height=320,
                        padding=28,
                        alignment=ft.Alignment.CENTER_RIGHT,
                        content=ft.Column(
                            controls=[
                                ft.Text(
                                    "تکنولوژی، یک قدم جلوتر",
                                    size=25,
                                    weight=ft.FontWeight.BOLD,
                                    color=WHITE,
                                ),
                                ft.Text(
                                    "بهترین لوازم دیجیتال با قیمت‌های باورنکردنی",
                                    size=13,
                                    color=WHITE,
                                ),
                                ft.FilledButton(
                                    "مشاهده محصولات",
                                    width=230,
                                    color=WHITE,
                                    icon=ft.Icons.ARROW_BACK,
                                    on_click=lambda e: search_products(""),
                                ),
                            ],
                            spacing=10,
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                        ),
                    ),
                ],
            ),
            border_radius=18,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
        )

    def category_section():
        items = []
        for name, icon in CATEGORIES:
            def choose_category(e, category=name):
                nonlocal selected_category
                selected_category = category
                refresh_products()

            items.append(
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Icon(icon, color=PURPLE, size=26),
                            ft.Text(name, size=11, color=DARK, text_align=ft.TextAlign.CENTER),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=7,
                    ),
                    bgcolor=WHITE,
                    border_radius=12,
                    padding=12,
                    min_width=310,
                    
                    expand=True,
                    on_click=choose_category,
                    ink=True,
                )
            )
        return ft.Row(controls=items, spacing=10, scroll=ft.ScrollMode.AUTO)

    def benefits():
        benefits_list = [
            (ft.Icons.LOCAL_SHIPPING, "ارسال سریع"),
            (ft.Icons.VERIFIED_USER, "ضمانت اصالت کالا"),
            (ft.Icons.HEADSET_MIC, "پشتیبانی ۲۴ ساعته"),
            (ft.Icons.REPLAY, "۷ روز ضمانت بازگشت"),
        ]
        return ft.ResponsiveRow(
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Icon(icon, color=PURPLE, size=24),
                            ft.Text(label, color=DARK, size=11, text_align=ft.TextAlign.CENTER),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=7,
                    ),
                    bgcolor=WHITE,
                    border_radius=12,
                    padding=12,
                    col={"xs": 6, "md": 3},
                )
                for icon, label in benefits_list
            ],
            spacing=10,
            run_spacing=10,
        )

    def discount_banner():
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Column(
                        controls=[
                            ft.Text("تخفیف ویژه پایان فصل!", size=21, weight=ft.FontWeight.BOLD, color=WHITE),
                            ft.Text("تا ۳۰٪ تخفیف روی محصولات منتخب", size=12, color=WHITE),
                        ],
                        spacing=8,
                        expand=True,
                    ),
                    ft.Icon(ft.Icons.HEADPHONES, size=72, color=WHITE),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            bgcolor=PURPLE,
            border_radius=16,
            padding=20,
        )

    def footer():
        def footer_column(title, links):
            return ft.Column(
                controls=[
                    ft.Text(title, color=WHITE, size=14, weight=ft.FontWeight.BOLD),
                    *[ft.Text(link, color="#D0D0E0", size=11) for link in links],
                ],
                spacing=8,
            )

        return ft.Container(
            content=ft.ResponsiveRow(
                controls=[
                    ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Text("NOVA SHOP", color=WHITE, size=22, weight=ft.FontWeight.BOLD),
                                ft.Text("تجربه‌ای آسان در خرید دیجیتال", color="#D0D0E0", size=11),
                            ],
                            spacing=8,
                        ),
                        col={"xs": 12, "md": 3},
                    ),
                    ft.Container(content=footer_column("دسترسی سریع", ["خانه", "فروشگاه", "درباره ما", "تماس با ما"]), col={"xs": 6, "md": 3}),
                    ft.Container(content=footer_column("خدمات مشتریان", ["پشتیبانی", "پیگیری سفارش", "سؤالات متداول"]), col={"xs": 6, "md": 3}),
                    ft.Container(content=footer_column("عضویت در خبرنامه", ["از تخفیف‌ها و محصولات جدید باخبر شوید"]), col={"xs": 12, "md": 3}),
                ],
                run_spacing=18,
            ),
            bgcolor=DARK,
            padding=24,
            border_radius=18,
        )

    page.add(
        ft.Column(
            controls=[
                header(),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            hero_banner(),
                            category_section(),
                            benefits(),
                            ft.Row(
                                controls=[
                                    ft.Text("محصولات پرفروش", size=20, weight=ft.FontWeight.BOLD, color=DARK),
                                    ft.TextButton("مشاهده همه ←", on_click=lambda e: search_products("")),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            product_area,
                            status_message,
                            discount_banner(),
                            ft.Text("جدیدترین محصولات", size=20, weight=ft.FontWeight.BOLD, color=DARK),
                            ft.ResponsiveRow(
                                controls=[
                                    ft.Container(
                                        content=ft.Column(
                                            controls=[
                                                ft.Image(src=p["image"], border_radius=30, width=380, height=210, fit=ft.BoxFit.COVER),
                                                ft.Text(p["name"], color=DARK, size=14, text_align=ft.TextAlign.CENTER),
                                                ft.Text(price_text(p["price"]), color=PURPLE, size=12, weight=ft.FontWeight.BOLD),
                                            ],
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                        ),
                                        bgcolor=WHITE,
                                        border_radius=12,
                                        padding=10,
                                        col={"xs": 6, "md": 3},
                                    )
                                    for p in PRODUCTS[:4]
                                ],
                                spacing=10,
                                run_spacing=10,
                            ),
                        ],
                        spacing=18,
                    ),
                    padding=16,
                ),
                footer(),
            ],
            spacing=0,
        )
    )
    refresh_products()


if __name__ == "__main__":
    ft.run(main, assets_dir="assets")