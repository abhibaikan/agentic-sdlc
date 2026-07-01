import string
import random
from typing import Optional
from sqlmodel import SQLModel, Session, select, create_engine
from .models import URL


def _make_code(length: int = 6) -> str:
    alphabet = string.ascii_letters + string.digits
    return ''.join(random.choice(alphabet) for _ in range(length))


class ShortenerService:
    def __init__(self, db_url: str):
        self.engine = create_engine(db_url, connect_args={"check_same_thread": False})
        SQLModel.metadata.create_all(self.engine)

    def create(self, target: str) -> URL:
        with Session(self.engine) as s:
            # simple collision avoidance
            for _ in range(5):
                code = _make_code()
                existing = s.exec(select(URL).where(URL.code == code)).first()
                if not existing:
                    url = URL(code=code, target=target, hits=0)
                    s.add(url)
                    s.commit()
                    s.refresh(url)
                    return url
            raise RuntimeError("Unable to generate unique code")

    def resolve(self, code: str) -> Optional[URL]:
        with Session(self.engine) as s:
            url = s.exec(select(URL).where(URL.code == code)).first()
            if url:
                url.hits += 1
                s.add(url)
                s.commit()
                s.refresh(url)
            return url

    def analytics(self, code: str) -> Optional[dict]:
        with Session(self.engine) as s:
            url = s.exec(select(URL).where(URL.code == code)).first()
            if not url:
                return None
            return {"code": url.code, "target": url.target, "hits": url.hits}
