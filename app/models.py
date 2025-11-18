from sqlalchemy import Column, Integer, String, DateTime
from .database import Base
from datetime import datetime

class TodoItem(Base):
    __tablename__ = "todo_items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True, nullable=True)
    completed = Column(Integer, default=0)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=True)

    @classmethod
    def create_todo_item(cls, db_session, title: str, description: str = None):
        new_item = cls(title=title, description=description, created_at=datetime.utcnow())
        db_session.add(new_item)
        db_session.commit()
        db_session.refresh(new_item)
        return new_item
    
    @staticmethod
    def get_item_by_id(db_session, item_id: int):
        return db_session.query(TodoItem).filter(TodoItem.id == item_id).first()
    
    @classmethod
    def update_todo_item(cls, db_session, item_id: int, title: str = None, description: str = None, completed: bool = None):
        item = db_session.query(cls).filter(cls.id == item_id).first()
        if item:
            if title is not None:
                item.title = title
            if description is not None:
                item.description = description
            if completed is not None:
                item.completed = int(completed)
            item.updated_at = datetime.utcnow()
            db_session.commit()
            db_session.refresh(item)
        return item
    
    @classmethod
    def delete_todo_item(cls, db_session, item_id: int):
        item = db_session.query(cls).filter(cls.id == item_id).first()
        if item:
            db_session.delete(item)
            db_session.commit()
        return item
    
    @classmethod
    def mark_item_completed(cls, db_session, item_id: int):
        item = db_session.query(cls).filter(cls.id == item_id).first()
        if item:
            item.completed = 1
            item.updated_at = datetime.utcnow()
            db_session.commit()
            db_session.refresh(item)
        return item