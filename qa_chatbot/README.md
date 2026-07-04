# Simple Q&A Chatbot (Django + ChatterBot)

A terminal based question and answer chatbot built with Django and
ChatterBot. The bot is trained on ChatterBot's built in English corpus
and stores everything it learns through the Django ORM.

## Requirements

* Python 3.10 or newer
* Internet access for the one time setup steps below

## Setup

1. Create and activate a virtual environment.

   ```
   python -m venv venv
   venv\Scripts\activate        (Windows)
   source venv/bin/activate     (macOS or Linux)
   ```

2. Install the packages listed in the manifest file.

   ```
   pip install -r requirements.txt
   ```

3. Download the small English language model that ChatterBot's tagger
   depends on. This only needs to run once per machine.

   ```
   python -m spacy download en_core_web_sm
   ```

4. Apply the database migrations that create the tables ChatterBot
   uses to store learned statements.

   ```
   python manage.py migrate
   ```

## Running the chatbot

```
python manage.py chat
```

The first run trains the bot on the English corpus, which can take a
minute or two. Type a message and press enter to see the bot reply.
Type quit, exit, or bye to end the session.

## Project layout

```
qa_chatbot/
    manage.py               Django's command line entry point
    requirements.txt        Manifest of required packages and versions
    qa_chatbot_project/     Project level settings, URLs, and WSGI/ASGI config
    chatapp/
        management/commands/chat.py   Terminal chat loop (main deliverable)
        models.py, admin.py, apps.py  Standard Django app files
```

## Troubleshooting

If step 3 above reports a missing model error when the chatbot starts,
confirm the machine has an active internet connection and rerun the
spacy download command shown in step 3. This is a one time download
of about twelve megabytes and is the only step in this project that
needs internet access beyond the initial package installation.
