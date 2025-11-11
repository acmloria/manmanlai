from abc import ABC, abstractmethod
from typing import Iterable, List, TypeVar, Generic

T = TypeVar("T")

class Storage(ABC, Generic[T]):
    @abstractmethod
    def append(self, item: T) -> None: ...

    @abstractmethod
    def read_all(self) -> List[T]: ...

    @abstractmethod
    def tail(self, n: int) -> List[T]: ...