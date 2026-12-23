import flet as ft

from .catalog import (
    CATEGORIES,
    DARK,
    MUTED,
    PRODUCTS,
    PURPLE,
    WHITE,
    price_text,
)


def build_product_card(product, is_favorite, on_add_to_cart, on_toggle_favorite):
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text(
                                product["discount"] + " تخفیف",
                                color=WHITE,
                                size=10,
                            ),
                            bgcolor="#EF4444",
                            padding=6,
                            border_radius=7,
                        ),
                        ft.IconButton(
                            icon=(
                                ft.Icons.FAVORITE
                                if is_favorite
                                else ft.Icons.FAVORITE_BORDER
                            ),
                            icon_color="#EF4444" if is_favorite else MUTED,
                            on_click=on_toggle_favorite,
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
                    error_content=ft.Icon(
                        ft.Icons.IMAGE_NOT_SUPPORTED,
                        size=36,
                        color=MUTED,
                    ),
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
                ft.Text(
                    price_text(product["price"]),
                    color=PURPLE,
                    weight=ft.FontWeight.BOLD,
                    size=12,
                ),
                ft.Text(
                    price_text(product["old_price"]),
                    color=MUTED,
                    size=10,
                    style=ft.TextStyle(
                        decoration=ft.TextDecoration.LINE_THROUGH,
                    ),
                ),
                ft.FilledButton(
                    "افزودن به سبد خرید",
                    color=WHITE,
                    icon=ft.Icons.ADD_SHOPPING_CART,
                    on_click=on_add_to_cart,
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


def build_header(
    page,
    search_field,
    cart_count,
    on_show_favorites,
    on_show_cart,
    on_search,
    on_show_account,
):
    logo = ft.Row(
        controls=[
            ft.Icon(ft.Icons.SHOPPING_BAG, color=PURPLE, size=30),
            ft.Text("NOVA SHOP", size=21, weight=ft.FontWeight.BOLD, color=DARK),
        ],
        spacing=7,
    )
    actions = ft.Row(
        controls=[
            ft.IconButton(
                icon=ft.Icons.PERSON_OUTLINE,
                tooltip="ورود به حساب کاربری",
                on_click=on_show_account,
            ),
            ft.IconButton(
                icon=ft.Icons.FAVORITE_BORDER,
                tooltip="علاقه‌مندی‌ها",
                on_click=on_show_favorites,
            ),
            ft.Stack(
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.SHOPPING_CART_OUTLINED,
                        tooltip="سبد خرید",
                        on_click=on_show_cart,
                    ),
                    ft.Container(
                        content=cart_count,
                        bgcolor=PURPLE,
                        padding=4,
                        border_radius=20,
                        right=0,
                        top=0,
                    ),
                ]
            ),
        ],
        spacing=0,
    )

    def nav_item(label, icon):
        return ft.TextButton(
            content=ft.Row(
                controls=[
                    ft.Icon(icon, size=16, color=PURPLE),
                    ft.Text(label, color=DARK, size=12),
                ],
                spacing=5,
            ),
            on_click=lambda _event: on_search("" if label == "خانه" else label),
        )

    navigation_items = [
        ("خانه", ft.Icons.HOME),
        ("موبایل", ft.Icons.SMARTPHONE),
        ("لپ‌تاپ", ft.Icons.LAPTOP),
        ("هدفون", ft.Icons.HEADPHONES),
        ("ساعت هوشمند", ft.Icons.WATCH),
        ("لوازم جانبی", ft.Icons.DEVICES),
        ("تماس با ما", ft.Icons.CONTACT_SUPPORT),
    ]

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
                        width=page.width,
                    ),
                    bgcolor=PURPLE,
                    padding=8,
                    border_radius=8,
                ),
                ft.Row(
                    controls=[logo, search_field, actions],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Row(
                    controls=[nav_item(label, icon) for label, icon in navigation_items],
                    alignment=ft.MainAxisAlignment.SPACE_AROUND,
                    scroll=ft.ScrollMode.AUTO,
                ),
            ],
            spacing=10,
        ),
        bgcolor=WHITE,
        padding=14,
    )


def build_hero_banner(page, on_browse_products):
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
                ft.Container(width=banner_width, height=320, bgcolor="#66000000"),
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
                                on_click=on_browse_products,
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


def build_category_section(on_select_category):
    items = []
    for name, icon in CATEGORIES:
        def choose_category(_event, category=name):
            on_select_category(category)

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


def build_benefits():
    benefits = [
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
            for icon, label in benefits
        ],
        spacing=10,
        run_spacing=10,
    )


def build_discount_banner():
    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(
                    controls=[
                        ft.Text(
                            "تخفیف ویژه پایان فصل!",
                            size=21,
                            weight=ft.FontWeight.BOLD,
                            color=WHITE,
                        ),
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


def build_footer():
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
                ft.Container(
                    content=footer_column(
                        "دسترسی سریع",
                        ["خانه", "فروشگاه", "درباره ما", "تماس با ما"],
                    ),
                    col={"xs": 6, "md": 3},
                ),
                ft.Container(
                    content=footer_column(
                        "خدمات مشتریان",
                        ["پشتیبانی", "پیگیری سفارش", "سؤالات متداول"],
                    ),
                    col={"xs": 6, "md": 3},
                ),
                ft.Container(
                    content=footer_column(
                        "عضویت در خبرنامه",
                        ["از تخفیف‌ها و محصولات جدید باخبر شوید"],
                    ),
                    col={"xs": 12, "md": 3},
                ),
            ],
            run_spacing=18,
        ),
        bgcolor=DARK,
        padding=24,
        border_radius=18,
    )


def build_newest_products():
    return ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Image(
                            src=product["image"],
                            border_radius=30,
                            width=380,
                            height=210,
                            fit=ft.BoxFit.COVER,
                        ),
                        ft.Text(
                            product["name"],
                            color=DARK,
                            size=14,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Text(
                            price_text(product["price"]),
                            color=PURPLE,
                            size=12,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=6,
                ),
                bgcolor=WHITE,
                border_radius=12,
                padding=10,
                col={"xs": 6, "md": 3},
            )
            for product in PRODUCTS[:4]
        ],
        spacing=10,
        run_spacing=10,
    )
