#  generate all models
from sqlalchemy import Column, Integer, String, UUID, Enum
from db import Base
import datetime
# from uuid import UUID
 

class UserRoles(Enum):
    USER = "user"
    ADMIN = "admin"
    SUPERUSER = "superuser"


class User(Base):
    __tablename__ = "users"

    id = Column(UUID, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String, index=True)
    hashed_password = Column(String)
    is_active = Column(Integer, default=1)
    role = Column(UserRoles, default=UserRoles.USER)
    updated_at = Column(String, default=str(datetime.datetime.utcnow()))
    created_at = Column(String, default=str(datetime.datetime.utcnow()))


class Theater(Base):
    __tablename__ = "theaters"

    id = Column(UUID, primary_key=True, index=True)
    name = Column(String, index=True)
    location = Column(String)
    updated_at = Column(String, default=str(datetime.datetime.utcnow()))
    created_at = Column(String, default=str(datetime.datetime.utcnow()))


class Screen(Base):
    __tablename__ = "screens"

    id = Column(UUID, primary_key=True, index=True)
    theater_id = Column(UUID, index=True)
    screen_number = Column(Integer)
    seat_capacity = Column(Integer)
    available_seats = Column(Integer)
    booked_seats = Column(Integer)
    updated_at = Column(String, default=str(datetime.datetime.utcnow()))
    created_at = Column(String, default=str(datetime.datetime.utcnow()))


class Movie(Base):
    __tablename__ = "movies"

    id = Column(UUID, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    duration = Column(Integer)  # duration in minutes
    rating = Column(String)
    updated_at = Column(String, default=str(datetime.datetime.utcnow()))
    created_at = Column(String, default=str(datetime.datetime.utcnow()))

class Show(Base):
    __tablename__ = "showtimes"

    id = Column(UUID, primary_key=True, index=True)
    movie_id = Column(UUID, index=True)
    screen_id = Column(UUID, index=True)
    start_time = Column(String)  # could be DateTime in a real app
    end_time = Column(String)    # could be DateTime in a real app
    price = Column(Integer)
    updated_at = Column(String, default=str(datetime.datetime.utcnow()))
    created_at = Column(String, default=str(datetime.datetime.utcnow()))

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(UUID, primary_key=True, index=True)
    user_id = Column(UUID, index=True)
    movie_id = Column(UUID, index=True)
    seat_number = Column(String)
    show_time = Column(String)  # could be DateTime in a real app
    updated_at = Column(String, default=str(datetime.datetime.utcnow()))
    created_at = Column(String, default=str(datetime.datetime.utcnow()))
