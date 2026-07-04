import ctypes
from ctypes import wintypes

def get_window_titles():
    user32 = ctypes.WinDLL('user32', use_last_error=True)

    enum_windows_proc = ctypes.WINFUNCTYPE(
        wintypes.BOOL,
        wintypes.HWND,
        wintypes.LPARAM,
    )

    user32.EnumWindows.argtypes = [enum_windows_proc, wintypes.LPARAM]
    user32.EnumWindows.restype = wintypes.BOOL
    user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
    user32.GetWindowTextLengthW.restype = ctypes.c_int
    user32.GetWindowTextW.argtypes = [
        wintypes.HWND,
        wintypes.LPWSTR,
        ctypes.c_int,
    ]
    user32.GetWindowTextW.restype = ctypes.c_int

    titles = []

    def foreach_window(hwnd, lparam):
        length = user32.GetWindowTextLengthW(hwnd)
        if length > 0:
            buf = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buf, length + 1)
            titles.append(buf.value)
        return 1

    callback = enum_windows_proc(foreach_window)
    if not user32.EnumWindows(callback, 0):
        error = ctypes.get_last_error()
        if error != 0:
            raise ctypes.WinError(error)

    return titles

if __name__ == "__main__":
    print(get_window_titles())
