

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-53ba3c5170004657b4a8aacc47fc7313-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY5ODUzOTMsInAiOnsicm9hIjp7Im5zIjpbIjBkZGViYWEwLTc2OTYtNGIwYy04Y2FmLTQ3N2VmNDQ4MTAzYiJdfSwicnciOnsibnMiOlsiMGRkZWJhYTAtNzY5Ni00YjBjLThjYWYtNDc3ZWY0NDgxMDNiIl19fSwicmlkIjoiMjg2NmE0MDUtOWE5NC00N2JiLWEyNzMtMTU1ZmNhN2JlMjcyIn0.XYunRdss6YngqQhQoX6xUP4E5piGX0437cryM_ol08HBiU7qbOfS12c9vzsXONYOPpD0qQGFcRUuq3ARuiEMBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

