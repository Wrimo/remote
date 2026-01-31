from sqlalchemy import (
    create_engine,
    String,
    Text,
    DateTime,
    ForeignKey,
    func,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker,
)
from sqlalchemy import event


# -------------------------
# Base
# -------------------------
class Base(DeclarativeBase):
    pass


# -------------------------
# Models
# -------------------------
class Question(Base):
    __tablename__ = "Question"

    QuestionID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    Category: Mapped[str] = mapped_column(String, nullable=False)
    QuestionText: Mapped[str] = mapped_column(Text, nullable=False)

    responses = relationship(
        "QuestionResponse",
        back_populates="question",
        cascade="all, delete-orphan",
    )


class QuestionResponse(Base):
    __tablename__ = "QuestionResponse"

    ResponseID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    QuestionID: Mapped[int] = mapped_column(
        ForeignKey("Question.QuestionID"),
        nullable=False,
    )
    FirstSentDate: Mapped[str] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )
    ResponseDate: Mapped[str | None] = mapped_column(DateTime, nullable=True)
    ResponseText: Mapped[str | None] = mapped_column(Text, nullable=True)

    question = relationship("Question", back_populates="responses")


class EmailLog(Base):
    __tablename__ = "EmailLog"

    EmailID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    Body: Mapped[str | None] = mapped_column(Text)
    DateSent: Mapped[str] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )


class ErrorLog(Base):
    __tablename__ = "ErrorLog"

    ErrorLogID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    Error: Mapped[str | None] = mapped_column(Text)
    DateCreated: Mapped[str] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )
