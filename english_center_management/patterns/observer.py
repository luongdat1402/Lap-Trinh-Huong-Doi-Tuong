from abc import ABC, abstractmethod


class IObserver(ABC):
    """Giao diện dành cho đối tượng quan sát (Observer)."""

    @abstractmethod
    def update(self, message: str) -> None:
        """Nhận và xử lý thông báo gửi đến từ Subject."""
        pass


class ISubject(ABC):
    """Giao diện dành cho đối tượng phát thông báo (Subject)."""

    @abstractmethod
    def attach(self, observer: IObserver) -> None:
        """Đăng ký đối tượng quan sát mới."""
        pass

    @abstractmethod
    def detach(self, observer: IObserver) -> None:
        """Hủy đăng ký đối tượng quan sát."""
        pass

    @abstractmethod
    def notify(self, message: str) -> None:
        """Gửi thông báo tới toàn bộ danh sách observers."""
        pass
