from sqlmodel import create_engine

sqlite_url = "sqlite:///database.db"

engine = create_engine(
    sqlite_url,
    echo=True,
    connect_args={"check_same_thread": False}
)