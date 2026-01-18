from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)

from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy import ForeignKey, Table
from typing import List


class User(db.Model):
    __tablename__ = 'users'  # Pluralized table name convention
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    builds: Mapped[List["Build"]] = relationship(
        back_populates="user",  # Corrected to match Build's relationship
        cascade="all, delete-orphan"
    )


class Gun(db.Model):
    __tablename__ = 'guns'  # Pluralized table name
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True, nullable=False)
    image: Mapped[str] = mapped_column(nullable=False)
    builds: Mapped[List["Build"]] = relationship(
        back_populates="gun",  # Corrected to match Build's relationship
        cascade="all, delete-orphan"
    )





tag_build_association = Table(
    'tag_build_association',
    db.Model.metadata,
    Column('tag_id', ForeignKey('tags.id'), primary_key=True),
    Column('build_id', ForeignKey('builds.id'), primary_key=True),
)


class Build(db.Model):
    __tablename__ = 'builds'  # Pluralized table name
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="builds")

    gun_id: Mapped[int] = mapped_column(ForeignKey("guns.id"))
    gun: Mapped["Gun"] = relationship(back_populates="builds")

    build_name: Mapped[str] = mapped_column(nullable=False)
    base: Mapped[str] = mapped_column(nullable=False)
    sight: Mapped[str] = mapped_column(nullable=True)
    handguard: Mapped[str] = mapped_column(nullable=False)
    stock: Mapped[str] = mapped_column(nullable=True)
    muzzle: Mapped[str] = mapped_column(nullable=True)
    grip: Mapped[str] = mapped_column(nullable=True)
    ergo: Mapped[str] = mapped_column(nullable=False)
    recoil: Mapped[str] = mapped_column(nullable=False)
    accuracy: Mapped[str] = mapped_column(nullable=False)


    tags: Mapped[List["Tag"]] = relationship(
        secondary=tag_build_association,
        back_populates="builds"
    )


class Tag(db.Model):
    __tablename__ = 'tags'  # Pluralized table name
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True, nullable=False)  # Simplified field name
    builds: Mapped[List["Build"]] = relationship(
        secondary=tag_build_association,
        back_populates="tags"
    )

class Mod(db.Model):
    __tablename__ = 'mods'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True, nullable=False)
    type: Mapped[str] = mapped_column(unique=False, nullable=False)



def create_table(app: Flask):
    with app.app_context():
        db.create_all()


def fill(app: Flask):
    with app.app_context():
        user = User(username='kek', password='123')
        db.session.add(user)
        db.session.commit()


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def create_tables(database_url: str, echo: bool = False):

    engine = create_engine(database_url, echo=echo)


    db.Model.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()
    session.close()

    print(f"Successfully created all tables in database: {database_url}")

if __name__ == '__main__':
    create_tables("sqlite:///gunsmith.db")
    print('tables made')

