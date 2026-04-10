import uuid


class UserService:
    def check_user_is_unique(self, email: str) -> bool:
        print(f'checking that user is unique with email: {email}')
        return True

    def create_user(self, email: str, hashed_password: str) -> bool:
        print(
            f'creating user with email: {email} and hashed '
            f'password: {hashed_password}'
        )
        return True


class PasswordHasherService:
    def encrypt_password(self, password: str) -> str:
        print(f'hashing password: {password}')
        return str(uuid.uuid4())

    def verify_password(self, password: str, hashed_password: str) -> bool:
        print(f'verifying password: {password}')
        return True


class EmailService:
    def send_activation_email(self, email: str) -> bool:
        print(f'sending activation email: {email}')
        return True


class AuthService:
    def __init__(self):
        self.user_service = UserService()
        self.password_hasher = PasswordHasherService()
        self.email_service = EmailService()

    def register_user(self, email, password) -> bool:
        if self.user_service.check_user_is_unique(email):
            hashed_password = self.password_hasher.encrypt_password(password)
            _ = self.user_service.create_user(
                email, hashed_password
            )
            self.email_service.send_activation_email(email)
            return True

        return False


if __name__ == '__main__':
    auth = AuthService()
    auth.register_user('test@test.com', '123456')
