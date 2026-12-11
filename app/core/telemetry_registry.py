import threading

class TelemetryRegistry:
    """Đăng ký đo kiểm hiệu năng đa luồng sử dụng mẫu Double-Checked Locking."""
    _instance = None
    _lock = threading.Lock()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls()
        return cls._instance
