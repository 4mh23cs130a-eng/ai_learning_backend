from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.kids_story_routes import router as KidsStoryRouter
from app.routes.notes_routes import router as NotesRouter
from app.routes.comic_routes import router as ComicRouter
from app.routes.music_routes import router as MusicRouter
from app.routes.user_routes import router as UserRouter

app = FastAPI(title="TechTales Kids AI Backend")

# Allow frontend (React) to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "TechTales Kids AI Backend Running!"}

# ROUTES
app.include_router(UserRouter, prefix="/users", tags=["Users"])
app.include_router(KidsStoryRouter, prefix="/kids/story", tags=["Kids Stories"])
app.include_router(NotesRouter, prefix="/kids/notes", tags=["Kids Notes"])
app.include_router(ComicRouter, prefix="/kids/comics", tags=["Kids Comics"])
app.include_router(MusicRouter, prefix="/kids/music", tags=["Kids Music"])