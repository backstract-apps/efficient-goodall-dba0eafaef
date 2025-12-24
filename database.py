

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f282ec64cbc04032bf3210a4f190bcc7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2MDI0NzMsInAiOnsicm9hIjp7Im5zIjpbIjFlOWNmODVjLTg4NDgtNDBlZi04MjA3LTkxNzg5Yzc1ZDY4ZiJdfSwicnciOnsibnMiOlsiMWU5Y2Y4NWMtODg0OC00MGVmLTgyMDctOTE3ODljNzVkNjhmIl19fSwicmlkIjoiYmY4YjJmYmYtNDQzMC00Mzk2LWJhODAtMWU3NDk1NGYzMTBiIn0.iZQN8l-rV9u65qk00hOqSpyMEAi6cWhPzADw_6Nglw7Sz5atyAiteiCbPrPp21k4IrmtMP60H8bOMmwXDsU5Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

