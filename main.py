from editor import Editor
from logging_listener import LoggingListener
from email_listener import EmailAlertsListener


def main() -> None:
    editor = Editor()

    logger = LoggingListener(
        "log.txt",
        "Someone has opened the file: %s"
    )

    email = EmailAlertsListener(
        "admin@example.com",
        "Someone has changed the file: %s"
    )

    editor.events.subscribe("open", logger)
    editor.events.subscribe("save", email)

    editor.open_file("example.txt")
    editor.save_file()


if __name__ == "__main__":
    main()
