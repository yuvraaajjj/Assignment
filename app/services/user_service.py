from sqlalchemy.orm import Session
from app import models


def create_user(db: Session, username: str):

    user = models.User(
        username=username
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_users(db: Session):

    return db.query(models.User).all()


def get_user(db: Session, user_id: int):

    return db.query(models.User).filter(
        models.User.id == user_id
    ).first()