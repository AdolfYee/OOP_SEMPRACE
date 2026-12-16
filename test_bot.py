import asyncio
from unittest.mock import AsyncMock

import pytest

from bot_oop import Media, Photo, Video, MediaDatabase


# Testovací databáze v dočasné složce, ne ta skutečná
@pytest.fixture
def db(tmp_path):
    database = MediaDatabase(tmp_path / "test.db")
    database.init()
    return database


def test_save_and_find(db):
    db.save(1, Photo("abc", "kočka"))
    media = db.find(1, "kočka")
    assert isinstance(media, Photo)
    assert media.file_id == "abc"


def test_not_found(db):
    assert db.find(1, "nic") is None


def test_same_caption_replaces_old(db):
    db.save(1, Photo("stary", "pes"))
    db.save(1, Video("novy", "pes"))
    media = db.find(1, "pes")
    assert isinstance(media, Video)
    assert media.file_id == "novy"


def test_users_are_separate(db):
    db.save(1, Photo("abc", "foto"))
    assert db.find(2, "foto") is None


# Dědičnost
def test_inheritance():
    assert isinstance(Photo("a", "b"), Media)
    assert isinstance(Video("a", "b"), Media)


# Polymorfismus: stejné volání send(), jiné chování
def test_polymorphism():
    message = AsyncMock()  # falešná zpráva místo Telegramu

    for media in [Photo("p1", "foto"), Video("v1", "film")]:
        asyncio.run(media.send(message))

    message.reply_photo.assert_awaited_once_with(photo="p1", caption="foto")
    message.reply_video.assert_awaited_once_with(video="v1", caption="film")
