import psycopg
from psycopg.errors import UniqueViolation

from auth import dummy_password_hash, hash_password, normalize_username, verify_password
from models import Question, User


class DuplicateUsername(ValueError):
    pass


class DuplicateQuestion(ValueError):
    pass


class Database:
    def __init__(self, connection_string: str):
        self.connection_string = connection_string

    def connect(self):
        return psycopg.connect(
            self.connection_string, connect_timeout=5, client_encoding="utf8"
        )

    def initialize(self) -> None:
        with self.connect() as connection:
            # Birden fazla uygulama aynı anda açılırsa tablo kurulumunu sıraya al.
            connection.execute("SELECT pg_advisory_xact_lock(3172026)")
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS app_users (
                    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS questions (
                    user_id BIGINT NOT NULL REFERENCES app_users(id) ON DELETE CASCADE,
                    question_id TEXT NOT NULL CHECK (btrim(question_id) <> ''),
                    title TEXT NOT NULL CHECK (btrim(title) <> ''),
                    duration BIGINT NOT NULL CHECK (duration > 0),
                    value INTEGER NOT NULL CHECK (value BETWEEN 1 AND 10),
                    topic TEXT NOT NULL CHECK (btrim(topic) <> ''),
                    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (user_id, question_id)
                )
                """
            )
            duration_type = connection.execute(
                "SELECT data_type FROM information_schema.columns "
                "WHERE table_schema = 'public' AND table_name = 'questions' "
                "AND column_name = 'duration'"
            ).fetchone()[0]
            if duration_type == "integer":
                connection.execute("ALTER TABLE questions ALTER COLUMN duration TYPE BIGINT")
            # Eski soruları koru; ders kodu sonradan eklenen kayıtlarda boş kalabilir.
            connection.execute(
                "ALTER TABLE questions ADD COLUMN IF NOT EXISTS "
                "course_code TEXT NOT NULL DEFAULT ''"
            )

    def register(self, username: str, password: str) -> User:
        username = normalize_username(username)
        password_hash = hash_password(password)
        try:
            with self.connect() as connection:
                row = connection.execute(
                    "INSERT INTO app_users (username, password_hash) VALUES (%s, %s) "
                    "RETURNING id, username",
                    (username, password_hash),
                ).fetchone()
        except UniqueViolation as error:
            raise DuplicateUsername("Bu kullanıcı adı zaten kullanılıyor.") from error
        return User(*row)

    def authenticate(self, username: str, password: str) -> User | None:
        try:
            username = normalize_username(username)
        except ValueError:
            return None
        with self.connect() as connection:
            row = connection.execute(
                "SELECT id, username, password_hash FROM app_users WHERE username = %s",
                (username,),
            ).fetchone()
        password_hash = row[2] if row else dummy_password_hash
        valid = verify_password(password, password_hash)
        if row and valid:
            return User(row[0], row[1])
        return None

    def list_questions(self, user_id: int) -> list[Question]:
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT question_id, title, duration, value, topic, course_code FROM questions "
                "WHERE user_id = %s ORDER BY created_at, question_id",
                (user_id,),
            ).fetchall()
        return [Question(*row) for row in rows]

    def add_question(self, user_id: int, question: Question) -> None:
        try:
            with self.connect() as connection:
                connection.execute(
                    "INSERT INTO questions "
                    "(user_id, question_id, title, duration, value, topic, course_code) "
                    "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    (
                        user_id, question.id, question.title,
                        question.duration, question.value, question.topic, question.course_code,
                    ),
                )
        except UniqueViolation as error:
            raise DuplicateQuestion(
                "Bu soru kimliği zaten kullanılıyor. Farklı bir kimlik girin."
            ) from error
