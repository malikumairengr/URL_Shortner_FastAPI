from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import random
import string

# Database setup
Base = declarative_base()

class URL(Base):
    __tablename__ = 'urls'
    id = Column(Integer, primary_key=True)
    short_code = Column(String, unique=True, index=True)
    long_url = Column(String)

engine = create_engine('sqlite:///urls.db', connect_args={"check_same_thread": False})
Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# FastAPI app
app = FastAPI(title="URL Shortener", description="A simple URL shortener using FastAPI")

# Pydantic models
class URLRequest(BaseModel):
    url: HttpUrl

# Helper function
def generate_short_code(length: int = 6) -> str:
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# Endpoints
@app.post("/shorten", response_model=dict)
def shorten_url(request: URLRequest):
    db = SessionLocal()
    try:
        # Generate unique short code
        short_code = generate_short_code()
        while db.query(URL).filter(URL.short_code == short_code).first():
            short_code = generate_short_code()

        # Save to database
        new_url = URL(short_code=short_code, long_url=str(request.url))
        db.add(new_url)
        db.commit()
        db.refresh(new_url)

        # Return the short URL
        short_url = f"http://localhost:8000/{short_code}"
        return {"short_url": short_url}
    finally:
        db.close()

@app.get("/{short_code}")
def redirect_to_url(short_code: str):
    db = SessionLocal()
    try:
        url_entry = db.query(URL).filter(URL.short_code == short_code).first()
        if not url_entry:
            raise HTTPException(status_code=404, detail="Short URL not found")
        return RedirectResponse(url=url_entry.long_url)
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Welcome to the URL Shortener API. Use POST /shorten to shorten a URL."}