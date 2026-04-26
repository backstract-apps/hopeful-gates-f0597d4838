

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ed78304125af412f99555920e7b60fee-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcyMTAyMzcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRjOWZjLTBjMDEtNzQzYy04OTAxLTRlNWZlNmFhZDQ2YSJdfSwicnciOnsibnMiOlsiMDE5ZGM5ZmMtMGMwMS03NDNjLTg5MDEtNGU1ZmU2YWFkNDZhIl19fSwicmlkIjoiMTBiMGMxMDItMTEyOS00ZGU5LWE5ZDQtMmZlNmUwNDc0ZWY2In0.QJK9rKiD5o8JaSoZpifrPCPHaTTr99Kn7G46qotvYPJIZwwbu9wH-8YLKz4KQQ9bLAxarI3_uYzqL9K0smp9Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

