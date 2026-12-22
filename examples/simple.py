"""Read up to five posts. Enter credentials only at the prompt."""
from getpass import getpass

from Yaython import Yay


def main():
    email = input("メールアドレス > ").strip()
    password = getpass("パスワード > ")
    code = getpass("2FA コード（不要なら Enter） > ").strip() or None
    with Yay(email, password, two_fa_code=code) as client:
        for post in client.timeline.iter_posts(limit=5):
            print(post.id, post.text)


if __name__ == "__main__":
    main()
