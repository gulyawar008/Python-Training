from fastapi import FastAPI
from utils.db import Base, engine

Base.metadata.create_all(engine)

app = FastAPI(title="My FastAPI App")

