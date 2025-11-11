import json
import os
from typing import List, Type, TypeVar, Generic
from ..logging_setup import get_logger

logger = get_logger(__name__)
T = TypeVar("T")

class JsonlStorage(Generic[T]):
    def __init__(self, path: str, model_cls: Type[T]) -> None:
        self.path = path
        self.model_cls = model_cls
        os.makedirs(os.path.dirname(path), exist_ok = True)

    def append(self, item: T) -> None:
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(item, default=lambda o: o.model_dump(by_alias = True), ensure_ascii=False) + "\n")
        logger.info("Appended to %s", self.path)

    def read_all(self) -> List[T]:
        if not os.path.exists(self.path):
            return []
        
        out: List[T] = []
        with open(self.path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                try:
                    data = json.loads(line)
                    out.append(self.model_cls(**data))

                except Exception:
                    logger.warning("Skipping malformed line in %s", self.path)
        return out
    
    def tail(self, n: int) -> List[T]:
        return self.read_all()[-n:]
