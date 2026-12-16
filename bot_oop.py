
import sqlite3

from telegram import Update, BotCommand
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = "9061323670:AAHIEMZVNlCj-d63SU5Tc9LmLDVNC6A-sOU"
DATABASE = "videos.db"



# Rodičovská třída pro uložený soubor
class Media:
    """Base class for a saved media file"""

    media_type = None  # value stored in the database
    name = None        # name shown to the user

    def __init__(self, file_id, caption):
        self.file_id = file_id
        self.caption = caption

    async def send(self, message):
        """Every child class has its own version"""
        pass


class Photo(Media):
    """Saved photo"""

    media_type = "photo"
    name = "fotka"

    async def send(self, message):
        await message.reply_photo(
            photo=self.file_id,
            caption=self.caption
        )


class Video(Media):
    """Saved video"""

    media_type = "video"
    name = "video"

    async def send(self, message):
        await message.reply_video(
            video=self.file_id,
            caption=self.caption
        )


# Třída pro práci s databází
class MediaDatabase:
    """All work with the SQLite database"""

    _media_classes = {
        Photo.media_type: Photo,
        Video.media_type: Video,
    }

    def __init__(self, path):
        self._path = path

    # Vytvoření a aktualizace databáze
    def init(self):
        with sqlite3.connect(self._path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS videos (
                    user_id INTEGER NOT NULL,
                    caption TEXT NOT NULL,
                    file_id TEXT NOT NULL,
                    media_type TEXT NOT NULL DEFAULT 'video',
                    PRIMARY KEY (user_id, caption)
                )
            """)

            # Aktualizace staré databáze
            columns = [
                row[1] for row in
                conn.execute("PRAGMA table_info(videos)")
            ]

            if "media_type" not in columns:
                conn.execute("""
                    ALTER TABLE videos
                    ADD COLUMN media_type TEXT
                    NOT NULL DEFAULT 'video'
                """)

    # Uložení mediálního souboru
    def save(self, user_id, media):
        with sqlite3.connect(self._path) as conn:
            conn.execute("""
                INSERT OR REPLACE INTO videos
                (user_id, caption, file_id, media_type)
                VALUES (?, ?, ?, ?)
            """, (user_id, media.caption, media.file_id, media.media_type))

    # Vyhledání mediálního souboru
    def find(self, user_id, caption):
        with sqlite3.connect(self._path) as conn:
            result = conn.execute("""
                SELECT file_id, media_type FROM videos
                WHERE user_id = ? AND caption = ?
            """, (user_id, caption)).fetchone()

        if not result:
            return None

        file_id, media_type = result
        media_class = self._media_classes.get(media_type, Media)
        return media_class(file_id, caption)


database = MediaDatabase(DATABASE)


# Příkaz /start
async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Ahoj! Jsem bot pro ukládání fotek a videí.\n\n"
        "Pošli mi fotku nebo video s popiskem "
        "a já ho uložím.\n\n"
        "Pro získání souboru zpět "
        "napiš jeho popisek.\n\n"
        "Více informací: /help"
    )


# Příkaz /help
async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Jak používat bota:\n\n"
        "1. Pošli fotku nebo video s popiskem.\n"
        "2. Bot soubor uloží pod tímto popiskem.\n"
        "3. Napiš popisek jako samostatnou zprávu.\n"
        "4. Bot pošle požadovanou fotku nebo video.\n\n"
        "Pokud uložíš nový soubor se stejným popiskem, "
        "starý bude nahrazen.\n\n"
        "/start — začít používat bota\n"
        "/help — návod"
    )


# Zpracování fotek a videí
async def handle_media(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.message

    if not message.caption or not message.caption.strip():
        await message.reply_text(
            "Pošli fotku nebo video spolu s popiskem!"
        )
        return

    user_id = update.effective_user.id
    caption = message.caption.strip().casefold()

    # Vytvoření objektu podle typu souboru
    if message.photo:
        media = Photo(message.photo[-1].file_id, caption)
    elif message.video:
        media = Video(message.video.file_id, caption)
    else:
        return

    database.save(user_id, media)

    await message.reply_text(
        f'Uloženo ({media.name}) pod popiskem: "{caption}"'
    )


# Zpracování textového dotazu
async def handle_text(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    user_id = update.effective_user.id
    caption = update.message.text.strip().casefold()

    media = database.find(user_id, caption)

    if not media:
        await update.message.reply_text(
            f'Soubor s popiskem "{caption}" nebyl nalezen.'
        )
        return

    # Polymorfismus: Photo i Video mají vlastní metodu send
    await media.send(update.message)


# Nastavení menu příkazů
async def setup_commands(application):
    await application.bot.set_my_commands([
        BotCommand("start", "Začít používat bota"),
        BotCommand("help", "Návod")
    ])


# Spuštění bota
def main():
    database.init()

    app = (
        Application.builder()
        .token(TOKEN)
        .post_init(setup_commands)
        .build()
    )

    private = filters.ChatType.PRIVATE

    app.add_handler(CommandHandler(
        "start", start, filters=private
    ))

    app.add_handler(CommandHandler(
        "help", help_command, filters=private
    ))

    app.add_handler(MessageHandler(
        private & (filters.PHOTO | filters.VIDEO),
        handle_media
    ))

    app.add_handler(MessageHandler(
        private & filters.TEXT & ~filters.COMMAND,
        handle_text
    ))

    print("Bot spuštěn!")
    app.run_polling()


if __name__ == "__main__":
    main()