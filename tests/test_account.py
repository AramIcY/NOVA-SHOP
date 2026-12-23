import unittest
from unittest.mock import AsyncMock, call, patch

from storefront.account import normalize_phone, show_account


class NormalizePhoneTests(unittest.TestCase):
    def test_normalizes_persian_digits(self):
        self.assertEqual(normalize_phone("۰۹۱۲۳۴۵۶۷۸۹"), "09123456789")

    def test_normalizes_international_number(self):
        self.assertEqual(normalize_phone("+98 912-345-6789"), "09123456789")

    def test_rejects_invalid_mobile_number(self):
        with self.assertRaises(ValueError):
            normalize_phone("02112345678")


class AccountDialogTests(unittest.IsolatedAsyncioTestCase):
    async def test_phone_otp_opens_and_loads_profile(self):
        class FakePage:
            def show_dialog(self, dialog):
                self.dialog = dialog

            def update(self):
                pass

            def pop_dialog(self):
                pass

        page = FakePage()
        session = {}
        with patch(
            "storefront.account._api_request_async",
            new_callable=AsyncMock,
        ) as api_request:
            api_request.side_effect = [
                {"otp": "123456"},
                {"access": "access-token", "refresh": "refresh-token"},
                {
                    "phone": "09123456789",
                    "first_name": "Aram",
                    "last_name": "Salehian",
                },
            ]
            await show_account(page, session)
            login_section = page.dialog.content.content.controls[0]
            login_controls = login_section.content.controls
            phone_field, send_button, code_field, verify_button = (
                login_controls[1],
                login_controls[2],
                login_controls[4],
                login_controls[5],
            )
            phone_field.value = "۰۹۱۲۳۴۵۶۷۸۹"
            await send_button.on_click(None)

            self.assertTrue(verify_button.visible)
            self.assertFalse(verify_button.disabled)
            self.assertEqual(session["phone"], "09123456789")

            code_field.value = "۱۲۳۴۵۶"
            await verify_button.on_click(None)

        profile_section = page.dialog.content.content.controls[1]
        profile_controls = profile_section.content.controls
        self.assertEqual(session["access"], "access-token")
        self.assertTrue(profile_section.visible)
        self.assertEqual(profile_controls[1].value, "09123456789")
        self.assertEqual(profile_controls[2].value, "Aram")
        self.assertEqual(profile_controls[3].value, "Salehian")
        self.assertEqual(page.dialog.title.value, "پروفایل کاربری")
        self.assertEqual(
            api_request.await_args_list[0],
            call("POST", "request-otp/", {"phone": "09123456789"}),
        )
        self.assertEqual(
            api_request.await_args_list[1],
            call(
                "POST",
                "verify-otp/",
                {"phone": "09123456789", "code": "123456"},
            ),
        )
