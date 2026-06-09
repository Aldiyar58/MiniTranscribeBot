from uuid import uuid4

from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError, OperationalError
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import not_, Integer, String, Text, ForeignKey

from app.extensions import db


class User(db.Model):
    __tablename__ = "user"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True
    )

    surname: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )

    password: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    tokens: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    plan_id: Mapped[int] = mapped_column(ForeignKey("plan.id"))

    #relationship
    transcripts: Mapped[list["Transcript"]] = relationship(
        back_populates="user"
    )

    plan: Mapped["Plan"] = relationship(back_populates="users")




    def __repr__(self):
        return '<User %r>' % self.id

    # Здесь конечно по современным арехтектурам лучшее перенести их в отдельный файл но так как это таск лежит здесь

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

    @classmethod
    def get_user_by_email(cls, email):
        return cls.query.filter_by(email=email).first()

    @classmethod
    def get_all_user_email(cls):
        real_users = cls.query.filter(not_(cls.email.contains('example'))).all()
        return [user.email for user in real_users]

    @classmethod
    def update_email(cls, email, new_email, password):
        user = cls.query.filter_by(email=email).first()
        if user and user.check_password(password):
            user.email = new_email
            try:
                db.session.commit()
                return True
            except (IntegrityError, OperationalError):
                db.session.rollback()
                return False
        return False

    @classmethod
    def update_password(cls, email, password, new_password):
        user = cls.get_user_by_email(email)
        if user and user.check_password(password):
            try:
                user.set_password(new_password)
                db.session.commit()
                return True
            except (IntegrityError, OperationalError):
                db.session.rollback()
        return False

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
