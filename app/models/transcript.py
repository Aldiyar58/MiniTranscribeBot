from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text

from app.extensions import db


class Transcript(db.Model):
    __tablename__ = 'transcript'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    duration = db.Column(db.Integer, nullable=False, default=0)
    transcript = db.Column(db.Text, nullable=False)

    # relationship
    user: Mapped["User"] = relationship(
        back_populates="transcripts"
    )
