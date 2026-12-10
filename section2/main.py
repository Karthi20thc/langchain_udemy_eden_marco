import os

from dotenv import load_dotenv

load_dotenv()


def main():
    print("Hello from section2!")
    print(os.environ.get("GOOGLE_APIKEY"))


if __name__ == "__main__":
    main()
