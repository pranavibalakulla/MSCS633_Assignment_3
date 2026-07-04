"""
Custom Django management command that runs an interactive, terminal based
question and answer session with a ChatterBot instance.

Usage:
    python manage.py chat

The command trains the bot the first time it runs (training the same
corpus again on later runs is skipped automatically once statements
already exist in the database) and then loops, reading a line of input
from the user, printing the bot's reply, and repeating until the user
types quit, exit, or bye.
"""

from django.core.management.base import BaseCommand
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Words that end the chat loop. Kept as a module level constant so the
# accepted exit words are easy to find and update in one place.
EXIT_COMMANDS = ('quit', 'exit', 'bye')


class Command(BaseCommand):
    """Runs the terminal chat client used for this assignment."""

    help = 'Starts an interactive terminal Q&A session with the trained chatbot.'

    def handle(self, *args, **options):
        """Entry point Django calls when "python manage.py chat" runs."""

        chatbot = self._build_chatbot()
        self._train_chatbot(chatbot)

        self.stdout.write(self.style.SUCCESS('Chatbot is ready. Type "quit" to exit.\n'))
        self._run_chat_loop(chatbot)

    def _build_chatbot(self):
        """Creates a ChatBot configured to store data through Django."""

        return ChatBot(
            'QABot',
            storage_adapter='chatterbot.storage.DjangoStorageAdapter',
            logic_adapters=['chatterbot.logic.BestMatch'],
        )

    def _train_chatbot(self, chatbot):
        """Trains the bot on the built in English conversation corpus.

        ChatterBot only needs to learn each statement once, so calling
        this on every run is safe: existing statements are recognized
        and are not duplicated in the database.
        """

        trainer = ChatterBotCorpusTrainer(chatbot)
        trainer.train('chatterbot.corpus.english')

    def _run_chat_loop(self, chatbot):
        """Reads user input, prints a reply, and repeats until exit."""

        while True:
            try:
                user_input = input('user: ')
            except (KeyboardInterrupt, EOFError):
                # Allow Ctrl+C or Ctrl+D to close the session gracefully
                # instead of printing a traceback.
                self.stdout.write('\nbot: Goodbye!')
                break

            if user_input.strip().lower() in EXIT_COMMANDS:
                self.stdout.write('bot: Goodbye!')
                break

            if not user_input.strip():
                # Ignore blank lines instead of sending them to the bot.
                continue

            response = chatbot.get_response(user_input)
            self.stdout.write(f'bot: {response}')
