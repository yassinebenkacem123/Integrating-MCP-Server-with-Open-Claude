from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os
load_dotenv()


engine = create_engine(os.getenv("DATABASE_URL"))

SessionLocal = sessionmaker(autoflush=False, bind=engine)

Base = declarative_base()

class Note(Base):
    __tablename__ = "notes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    title = Column(String, nullable=False, index=True, unique=True)
    content = Column(String, nullable=False)


Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class NoteRepository:

    @staticmethod
    def get_notes_by_user(user_id:str)-> list[Note]:
        db = SessionLocal()
        try:
            return db.query(Note).filter(Note.user_id == user_id).all()
        finally:
            db.close()

    @staticmethod
    def create_note(user_id:str, content:str, title:str)->Note:
        db = SessionLocal()
        try:
            note = Note(user_id=user_id, content=content, title=title)
            db.add(note)
            db.commit()
            db.refresh(note)
            return note
        finally:
            db.close()

    @staticmethod
    def delete_user_note(user_id: str, note_title: str) -> bool:
        db = SessionLocal()
        try:
            note = (
                db.query(Note)
                .filter(Note.title == note_title, Note.user_id == user_id)
                .first()
            )
            if note is None:
                return False

            db.delete(note)
            db.commit()
            return True
        finally:
            db.close()
