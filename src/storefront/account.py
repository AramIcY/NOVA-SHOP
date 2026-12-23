import asyncio
import json
import os
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import flet as ft

from .catalog import BORDER, DARK, GREEN, MUTED, PURPLE, WHITE


API_BASE_URL = os.environ.get(
    "NOVA_API_URL",
    "http://127.0.0.1:8000/api/auth",
).rstrip("/")
FIELD_COLOR = "#F8F8FC"
HINT_COLOR = "#B8B8C2"
PHONE_DIGIT_TRANSLATION = str.maketrans(
    "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩",
    "01234567890123456789",
)


class AccountAPIError(Exception):
    pass


def normalize_phone(value):
    phone = re.sub(r"[\s().-]", "", (value or "").translate(PHONE_DIGIT_TRANSLATION))
    if phone.startswith("0098"):
        phone = "0" + phone[4:]
    elif phone.startswith("+98"):
        phone = "0" + phone[3:]
    elif phone.startswith("98") and len(phone) == 12:
        phone = "0" + phone[2:]
    elif len(phone) == 10 and phone.startswith("9"):
        phone = "0" + phone

    if not re.fullmatch(r"09\d{9}", phone):
        raise ValueError("شماره موبایل را با قالب ۰۹۱۲۳۴۵۶۷۸۹ وارد کنید.")
    return phone


def _error_message(payload):
    if isinstance(payload, dict):
        for key in ("detail", "message"):
            message = payload.get(key)
            if isinstance(message, str):
                return message
        for value in payload.values():
            if isinstance(value, list) and value:
                return str(value[0])
            if isinstance(value, str):
                return value
    return "درخواست توسط سرور پذیرفته نشد."


def _api_request(method, endpoint, payload=None, access_token=None):
    headers = {"Accept": "application/json"}
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode("utf-8")
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"

    request = Request(
        f"{API_BASE_URL}/{endpoint}",
        data=body,
        headers=headers,
        method=method,
    )
    try:
        with urlopen(request, timeout=10) as response:
            response_body = response.read().decode("utf-8")
    except HTTPError as error:
        try:
            error_payload = json.loads(error.read().decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            error_payload = None
        raise AccountAPIError(_error_message(error_payload)) from error
    except (TimeoutError, URLError) as error:
        raise AccountAPIError(
            "اتصال به سرور حساب کاربری برقرار نشد؛ مطمئن شوید Django در حال اجراست."
        ) from error

    try:
        return json.loads(response_body) if response_body else {}
    except json.JSONDecodeError as error:
        raise AccountAPIError("پاسخ سرور قابل خواندن نیست.") from error


async def _api_request_async(method, endpoint, payload=None, access_token=None):
    return await asyncio.to_thread(
        _api_request,
        method,
        endpoint,
        payload,
        access_token,
    )


async def show_account(page, session):
    phone_field = ft.TextField(
        label="شماره تلفن همراه",
        hint_text="۰۹۱۲۳۴۵۶۷۸۹",
        hint_style=ft.TextStyle(color="#9E9B9B"),
        prefix_icon=ft.Icons.PHONE_ANDROID,
        keyboard_type=ft.KeyboardType.PHONE,
        text_align=ft.TextAlign.CENTER,
        text_style=ft.TextStyle(color=DARK),
        border_color=BORDER,
        focused_border_color=PURPLE,
        border_radius=12,
        filled=True,
        fill_color=FIELD_COLOR,
        content_padding=14,
        text_size=14,
        max_length=15,
        width=340,
    )
    code_field = ft.TextField(
        label="کد تأیید",
        hint_text="کد ۶ رقمی",
        hint_style=ft.TextStyle(color="#9E9B9B"),
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        text_style=ft.TextStyle(color=DARK),
        border_color=BORDER,
        focused_border_color=PURPLE,
        border_radius=12,
        filled=True,
        fill_color=FIELD_COLOR,
        content_padding=14,
        text_size=16,
        max_length=6,
        width=340,
    )
    first_name_field = ft.TextField(
        label="نام",
        prefix_icon=ft.Icons.PERSON_OUTLINE,
        border_color=BORDER,
        focused_border_color=PURPLE,
        border_radius=12,
        filled=True,
        fill_color=FIELD_COLOR,
        content_padding=14,
        width=340,
    )
    last_name_field = ft.TextField(
        label="نام خانوادگی",
        prefix_icon=ft.Icons.PERSON_OUTLINE,
        border_color=BORDER,
        focused_border_color=PURPLE,
        border_radius=12,
        filled=True,
        fill_color=FIELD_COLOR,
        content_padding=14,
        width=340,
    )
    profile_phone = ft.Text(color=DARK, size=13)
    status = ft.Text(size=12, text_align=ft.TextAlign.CENTER, max_lines=3)

    async def send_code(_event):
        verify_button.disabled = True
        code_field.value = ""
        try:
            phone = normalize_phone(phone_field.value)
        except ValueError as error:
            status.value = str(error)
            status.color = "#EF4444"
            page.update()
            return

        send_button.disabled = True
        status.value = "در حال ارسال کد..."
        status.color = DARK
        page.update()
        try:
            result = await _api_request_async(
                "POST",
                "request-otp/",
                {"phone": phone},
            )
            session["phone"] = phone
            phone_field.value = phone
            verify_button.disabled = False
            test_code = result.get("otp")
            if test_code:
                status.value = (
                    f"کد آزمایشی: {test_code} "
                    "(ارسال پیامک در بک‌اند هنوز فعال نشده است.)"
                )
            else:
                status.value = "کد تأیید برای شماره شما ارسال شد."
            status.color = GREEN
        except AccountAPIError as error:
            status.value = str(error)
            status.color = "#EF4444"
        finally:
            send_button.disabled = False
            page.update()

    async def load_profile():
        status.value = "در حال دریافت اطلاعات پروفایل..."
        status.color = DARK
        page.update()
        try:
            profile = await _api_request_async(
                "GET",
                "profile/",
                access_token=session["access"],
            )
            first_name_field.value = profile.get("first_name", "")
            last_name_field.value = profile.get("last_name", "")
            profile_phone.value = profile.get("phone", session.get("phone", ""))
            status.value = ""
        except AccountAPIError as error:
            status.value = str(error)
            status.color = "#EF4444"
        page.update()

    async def verify_code(_event):
        code = (code_field.value or "").translate(PHONE_DIGIT_TRANSLATION).strip()
        if not re.fullmatch(r"\d{6}", code):
            status.value = "کد تأیید باید ۶ رقم باشد."
            status.color = "#EF4444"
            page.update()
            return

        verify_button.disabled = True
        status.value = "در حال بررسی کد..."
        status.color = DARK
        page.update()
        try:
            result = await _api_request_async(
                "POST",
                "verify-otp/",
                {"phone": session["phone"], "code": code},
            )
            access_token = result.get("access")
            refresh_token = result.get("refresh")
            if not access_token or not refresh_token:
                raise AccountAPIError("پاسخ ورود از سرور کامل نیست.")
            session["access"] = access_token
            session["refresh"] = refresh_token
            login_section.visible = False
            profile_section.visible = True
            dialog_title.value = "پروفایل کاربری"
            page.update()
            await load_profile()
        except AccountAPIError as error:
            status.value = str(error)
            status.color = "#EF4444"
            page.update()
        finally:
            verify_button.disabled = False
            page.update()

    async def save_profile(_event):
        first_name = (first_name_field.value or "").strip()
        last_name = (last_name_field.value or "").strip()
        if not first_name or not last_name:
            status.value = "لطفاً نام و نام خانوادگی را وارد کنید."
            status.color = "#EF4444"
            page.update()
            return

        save_button.disabled = True
        status.value = "در حال ذخیره..."
        status.color = DARK
        page.update()
        try:
            profile = await _api_request_async(
                "PATCH",
                "profile/",
                {"first_name": first_name, "last_name": last_name},
                session["access"],
            )
            first_name_field.value = profile.get("first_name", first_name)
            last_name_field.value = profile.get("last_name", last_name)
            status.value = "اطلاعات پروفایل ذخیره شد."
            status.color = GREEN
        except AccountAPIError as error:
            status.value = str(error)
            status.color = "#EF4444"
        finally:
            save_button.disabled = False
            page.update()

    def logout(_event):
        session.clear()
        phone_field.value = ""
        code_field.value = ""
        verify_button.disabled = True
        login_section.visible = True
        profile_section.visible = False
        dialog_title.value = "ورود با شماره تلفن"
        status.value = ""
        page.update()

    send_button = ft.FilledButton(
        "ارسال کد تأیید",
        icon=ft.Icons.SMS_OUTLINED,
        on_click=send_code,
        color=WHITE,
        width=340,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=14,
        ),
    )
    verify_button = ft.FilledButton(
        "تأیید کد و ورود",
        icon=ft.Icons.LOGIN,
        on_click=verify_code,
        color=WHITE,
        disabled=True,
        width=340,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=14,
        ),
    )
    save_button = ft.FilledButton(
        "ذخیره پروفایل",
        icon=ft.Icons.SAVE_OUTLINED,
        on_click=save_profile,
        color=WHITE,
        width=340,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=14,
        ),
    )
    login_section = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Icon(
                                ft.Icons.PHONE_ANDROID,
                                color=PURPLE,
                                size=24,
                            ),
                            bgcolor="#EEEAFE",
                            border_radius=14,
                            padding=12,
                        ),
                        ft.Column(
                            controls=[
                                ft.Text(
                                    "ورود سریع و امن",
                                    color=DARK,
                                    size=15,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Text(
                                    "شماره تلفن و کد تأیید را وارد کنید.",
                                    color=MUTED,
                                    size=12,
                                ),
                            ],
                            spacing=4,
                        ),
                    ],
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                phone_field,
                send_button,
                ft.Divider(height=1, color=BORDER),
                code_field,
                verify_button,
            ],
            spacing=14,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=WHITE,
        border_radius=18,
        padding=18,
        visible=not bool(session.get("access")),
    )
    profile_section = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "اطلاعات حساب شما",
                    color=DARK,
                    size=15,
                    weight=ft.FontWeight.BOLD,
                ),
                profile_phone,
                first_name_field,
                last_name_field,
                save_button,
                ft.TextButton("خروج از حساب", on_click=logout),
            ],
            spacing=12,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=WHITE,
        border_radius=18,
        padding=18,
        visible=bool(session.get("access")),
    )
    dialog_title = ft.Text(
        "پروفایل کاربری" if session.get("access") else "ورود با شماره تلفن"
    )
    if session.get("phone"):
        phone_field.value = session["phone"]

    def close_dialog(_event):
        page.pop_dialog()
        page.update()

    dialog = ft.AlertDialog(
        modal=True,
        title=dialog_title,
        content=ft.Container(
            content=ft.Column(
                controls=[login_section, profile_section, status],
                tight=True,
                spacing=14,
            ),
            width=380,
            padding=8,
        ),
        actions=[
            ft.TextButton("بستن", on_click=close_dialog)
        ],
    )
    page.show_dialog(dialog)
    page.update()

    if session.get("access"):
        await load_profile()
