from pathlib import Path

from streamlit.testing.v1 import AppTest

from tests.postgres_support import PostgreSQLTestCase


class LoginTests(PostgreSQLTestCase):
    def setUp(self):
        super().setUp()
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        self.app = AppTest.from_file(str(app_path), default_timeout=20)
        self.app.secrets["database"] = {"url": self.connection_string}
        self.app.run()

    def test_wrong_password_does_not_open_question_form(self):
        self.app.text_input(key="login_username").input(self.user.username)
        self.app.text_input(key="login_password").input("YanlisParola")
        self.app.button[-1].click().run()

        self.assertFalse(self.app.exception)
        self.assertIn("hatalı", self.app.error[0].value)
        with self.assertRaises(KeyError):
            self.app.session_state["user"]
        self.assertEqual(len(self.app.text_area), 0)

    def test_registration_checks_confirmation_and_opens_private_pool(self):
        username = self.new_username()
        self.app.radio[0].set_value("Kayıt ol").run()
        self.app.text_input(key="login_username").input(username)
        self.app.text_input(key="login_password").input(self.password)
        self.app.text_input(key="login_confirmation").input("FarkliParola")
        self.app.button[-1].click().run()
        self.assertTrue(self.app.error)
        self.assertIsNone(self.database.authenticate(username, self.password))

        self.app.text_input(key="login_confirmation").input(self.password)
        self.app.button[-1].click().run()

        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.session_state["user"].username, username)
        for key in ("login_password", "login_confirmation"):
            with self.assertRaises(KeyError):
                self.app.session_state[key]
        self.assertEqual(len(self.app.text_area), 1)
