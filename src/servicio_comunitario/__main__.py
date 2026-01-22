from servicio_comunitario.app.student_processor import GmailBotFacade
from servicio_comunitario import paths


def main():
    bot = GmailBotFacade(paths)
    bot.process_student_attachments(max_emails=10)


if __name__ == "__main__":
    main()
