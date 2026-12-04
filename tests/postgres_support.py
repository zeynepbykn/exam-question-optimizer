import os
from unittest import SkipTest, TestCase
from uuid import uuid4

from database import Database


class PostgreSQLTestCase(TestCase):
    password = "DenemeParola42!"

    @classmethod
    def setUpClass(cls):
        cls.connection_string = os.environ.get("TEST_DATABASE_URL")
        if not cls.connection_string:
            raise SkipTest("PostgreSQL testleri için TEST_DATABASE_URL ayarlanmalı.")
        cls.database = Database(cls.connection_string)
        cls.database.initialize()

    def setUp(self):
        self.usernames = []
        self.user = self.create_user()

    def new_username(self):
        username = "test_" + uuid4().hex
        self.usernames.append(username)
        return username

    def create_user(self):
        return self.database.register(self.new_username(), self.password)

    def tearDown(self):
        # Yalnızca bu testin oluşturduğu geçici hesapları ve sorularını temizle.
        with self.database.connect() as connection:
            connection.execute(
                "DELETE FROM app_users WHERE username = ANY(%s)", (self.usernames,)
            )
