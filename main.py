""" def main():
    print("=" * 60)
    print("AI Enterprise Orchestrator")
    print("=" * 60)
    print("Welcome to Lesson 1!")
    print("Your development environment is ready.")
    print("=" * 60)


if __name__ == "__main__":
    main() """

from config.settings import settings


def main():
    print("=" * 60)
    print(settings.app_name)
    print(f"Version : {settings.app_version}")
    print(f"Log Level : {settings.log_level}")
    print("=" * 60)


if __name__ == "__main__":
    main()