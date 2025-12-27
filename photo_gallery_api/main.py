from fastapi import FastAPI
from photo_gallery_api.database import Base, engine

# импортируем модели, чтобы SQLAlchemy их увидел
from models import user, photo, album, tag, upload

# импортируем роутеры
from routers import auth, photos, albums, tags, upload

app = FastAPI(title="Photo Gallery API")

# создаём таблицы в базе
Base.metadata.create_all(bind=engine)

# подключаем роутеры
app.include_router(auth.router)
app.include_router(photos.router)
app.include_router(albums.router)
app.include_router(tags.router)
app.include_router(upload.router)
