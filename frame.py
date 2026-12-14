import ctypes
import json
import math
import os
import sys
from datetime import datetime

os.environ.setdefault("QT_QPA_PLATFORM", "windows:fontengine=freetype")

from PyQt6.QtCore import (
    QAbstractNativeEventFilter,
    QEasingCurve,
    QEvent,
    QPoint,
    QPointF,
    QPropertyAnimation,
    QRect,
    QRectF,
    Qt,
    QTimer,
    pyqtSignal,
)
from PyQt6.QtGui import (
    QAction,
    QColor,
    QCursor,
    QFont,
    QFontDatabase,
    QIcon,
    QImage,
    QKeySequence,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPainterPathStroker,
    QPen,
    QPixmap,
    QShortcut,
)
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QFrame,
    QGraphicsOpacityEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMenu,
    QPushButton,
    QScrollArea,
    QSizeGrip,
    QSlider,
    QStackedWidget,
    QSystemTrayIcon,
    QVBoxLayout,
    QWidget,
)

IS_FROZEN = getattr(sys, "frozen", False)
BUNDLE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
EXE_DIR = os.path.dirname(sys.executable) if IS_FROZEN else os.path.dirname(os.path.abspath(__file__))


def _resolve_data_dir() -> str:
    try:
        probe = os.path.join(EXE_DIR, ".frame_wtest")
        with open(probe, "w") as f:
            f.write("1")
        os.remove(probe)
        return EXE_DIR
    except Exception:
        d = os.path.join(os.environ.get("APPDATA", EXE_DIR), "FRAME")
        os.makedirs(d, exist_ok=True)
        return d


APP_DIR = BUNDLE_DIR
DATA_DIR = _resolve_data_dir()
CONFIG_PATH = os.path.join(DATA_DIR, "config.json")
FONTS_DIR = os.path.join(BUNDLE_DIR, "fonts")

FONT_ORDER = ["Unbounded", "Onest", "Manrope", "Inter", "Montserrat", "JetBrains Mono"]
FONT_PREFIX = {
    "Unbounded": "Unbounded-",
    "Onest": "Onest-",
    "Manrope": "Manrope-",
    "Inter": "Inter-",
    "Montserrat": "Montserrat-",
    "JetBrains Mono": "JetBrainsMono-",
}

THEMES = {
    "sakura": {
        "name_ru": "Сакура",
        "name_en": "Sakura",
        "window": "#FDF4F7",
        "sidebar": "#F7E5EC",
        "card_act": "#FFFFFF",
        "card_hov": "#F1D6E1",
        "border": "#E9CED9",
        "text": "#351D28",
        "muted": "#9A7485",
        "accent": "#D65A8A",
        "pill": "#FFFFFF",
    },
    "ceramic": {
        "name_ru": "Керамика",
        "name_en": "Ceramic",
        "window": "#FAFBFD",
        "sidebar": "#F0F2F7",
        "card_act": "#FFFFFF",
        "card_hov": "#E5E9F2",
        "border": "#DFE3ED",
        "text": "#181B24",
        "muted": "#6F788C",
        "accent": "#2563EB",
        "pill": "#FFFFFF",
    },
    "cream": {
        "name_ru": "Тёплый крем",
        "name_en": "Warm Cream",
        "window": "#FBF8F1",
        "sidebar": "#F2ECE0",
        "card_act": "#FFFFFF",
        "card_hov": "#E8DFCE",
        "border": "#E3D9C6",
        "text": "#2D251C",
        "muted": "#8C7D6B",
        "accent": "#C26227",
        "pill": "#FFFFFF",
    },
    "matcha": {
        "name_ru": "Матча",
        "name_en": "Matcha",
        "window": "#F4F8F2",
        "sidebar": "#E7F0E3",
        "card_act": "#FFFFFF",
        "card_hov": "#D8E6D2",
        "border": "#CFDFC8",
        "text": "#1D2C1E",
        "muted": "#6B826D",
        "accent": "#4D8B55",
        "pill": "#FFFFFF",
    },
    "espresso": {
        "name_ru": "Эспрессо",
        "name_en": "Espresso",
        "window": "#1C1715",
        "sidebar": "#15110F",
        "card_act": "#2A221F",
        "card_hov": "#241D1A",
        "border": "#312824",
        "text": "#F2E9E1",
        "muted": "#9E8D82",
        "accent": "#D98A54",
        "pill": "#261F1C",
    },
    "nord": {
        "name_ru": "Сумерки",
        "name_en": "Nord Dusk",
        "window": "#1B1F27",
        "sidebar": "#14171E",
        "card_act": "#262C37",
        "card_hov": "#222731",
        "border": "#2D3442",
        "text": "#ECEFF4",
        "muted": "#8C98AD",
        "accent": "#81A1C1",
        "pill": "#232833",
    },
}

BACKDROPS = [
    ("sakura", "Сакура", "Sakura", "#FBD3E9", "#BB377D"),
    ("sunset", "Закат", "Sunset", "#FF9A8B", "#FF6A88"),
    ("ocean", "Океан", "Ocean", "#89F7FE", "#66A6FF"),
    ("tokyo", "Токио", "Tokyo", "#232526", "#414345"),
    ("matcha", "Матча", "Matcha", "#D4FC79", "#96E6A1"),
    ("violet", "Фиолет", "Violet", "#A18CD1", "#FBC2EB"),
    ("clean", "Белый", "White", "#FFFFFF", "#F3F4F6"),
    ("transparent", "Без фона", "None", None, None),
]

ANNO_COLORS = ["#EF4444", "#D65A8A", "#2563EB", "#10B981", "#F59E0B", "#FFFFFF", "#181B24"]

STRINGS = {
    "ru": {
        "capture_area": "Область",
        "capture_full": "Экран",
        "from_clip": "Буфер",
        "copy": "Копировать",
        "copied": "Скопировано в буфер!",
        "save": "PNG",
        "saved": "Сохранено!",
        "undo": "Отменить",
        "clear_anno": "Сброс",
        "tool_none": "Рука",
        "tool_select": "Выбор",
        "tool_crop": "Обрезка",
        "tool_pen": "Кисть",
        "tool_arrow": "Стрелка",
        "tool_rect": "Рамка",
        "tool_blur_brush": "Блюр кисть",
        "tool_blur": "Блюр блок",
        "tool_text": "Текст",
        "tool_eraser": "Ластик",
        "sec_backdrop": "ФОН СКРИНШОТА",
        "sec_style": "ОФОРМЛЕНИЕ",
        "sec_tools": "ИНСТРУМЕНТЫ",
        "sec_color": "ЦВЕТ АННОТАЦИЙ",
        "padding": "Отступ",
        "radius": "Скругление",
        "shadow": "Тень",
        "thickness": "Толщина",
        "sec_resize": "РАЗМЕР ИЗОБРАЖЕНИЯ",
        "apply": "Ок",
        "upscale_done": "Апскейл 2× выполнен!",
        "empty_title": "Сделай скриншот или вставь картинку",
        "empty_sub": "Alt + Shift + S — выделить область  ·  Ctrl + V — вставить из буфера",
        "settings": "Настройки",
        "sec_theme": "ТЕМА ОФОРМЛЕНИЯ",
        "sec_font": "ШРИФТ",
        "sec_lang": "ЯЗЫК / LANGUAGE",
        "text_ph": "Текст... (Enter)",
        "fit": "Вписать",
        "tray_capture": "Сделать скриншот (Alt+Shift+S)",
        "tray_open": "Открыть FRAME",
        "tray_exit": "Выход",
        "overlay_hint": "Выдели область мышкой  ·  Esc — отмена",
    },
    "en": {
        "capture_area": "Area",
        "capture_full": "Screen",
        "from_clip": "Paste",
        "copy": "Copy",
        "copied": "Copied to clipboard!",
        "save": "PNG",
        "saved": "Saved!",
        "undo": "Undo",
        "clear_anno": "Clear",
        "tool_none": "Pan",
        "tool_select": "Select",
        "tool_crop": "Crop",
        "tool_pen": "Pen",
        "tool_arrow": "Arrow",
        "tool_rect": "Rect",
        "tool_blur_brush": "Blur Brush",
        "tool_blur": "Blur Box",
        "tool_text": "Text",
        "tool_eraser": "Eraser",
        "sec_backdrop": "BACKDROP",
        "sec_style": "FRAME STYLE",
        "sec_tools": "ANNOTATIONS",
        "sec_color": "STROKE COLOR",
        "padding": "Padding",
        "radius": "Radius",
        "shadow": "Shadow",
        "thickness": "Thickness",
        "sec_resize": "IMAGE SIZE",
        "apply": "Apply",
        "upscale_done": "2× Upscale applied!",
        "empty_title": "Capture a screenshot or paste an image",
        "empty_sub": "Alt + Shift + S — capture area  ·  Ctrl + V — paste from clipboard",
        "settings": "Settings",
        "sec_theme": "THEME",
        "sec_font": "FONT",
        "sec_lang": "LANGUAGE / ЯЗЫК",
        "text_ph": "Type text... (Enter)",
        "fit": "Fit",
        "tray_capture": "Capture Area (Alt+Shift+S)",
        "tray_open": "Open FRAME",
        "tray_exit": "Exit",
        "overlay_hint": "Drag to select area  ·  Esc to cancel",
    },
}

_LOADED_FAMILIES: dict[str, str] = {}


def _trim_memory():
    try:
        h = ctypes.windll.kernel32.GetCurrentProcess()
        ctypes.windll.psapi.EmptyWorkingSet(h)
    except Exception:
        pass


def load_json(path: str, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save_json(path: str, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def discover_fonts() -> list[str]:
    if not os.path.isdir(FONTS_DIR):
        return ["Segoe UI"]
    files = os.listdir(FONTS_DIR)
    found = [fam for fam in FONT_ORDER if any(f.startswith(FONT_PREFIX[fam]) and f.endswith(".ttf") for f in files)]
    return found or ["Segoe UI"]


def ensure_font_loaded(fam: str) -> str:
    if fam in _LOADED_FAMILIES:
        return _LOADED_FAMILIES[fam]
    if not os.path.isdir(FONTS_DIR) or fam not in FONT_PREFIX:
        return fam
    prefix = FONT_PREFIX[fam]
    resolved = fam
    for fn in sorted(os.listdir(FONTS_DIR)):
        if fn.startswith(prefix) and fn.endswith(".ttf"):
            fid = QFontDatabase.addApplicationFont(os.path.join(FONTS_DIR, fn))
            if fid != -1:
                fams = QFontDatabase.applicationFontFamilies(fid)
                if fams:
                    resolved = fams[0]
    _LOADED_FAMILIES[fam] = resolved
    return resolved


class HotkeyFilter(QAbstractNativeEventFilter):
    def __init__(self, hotkey_id: int, callback):
        super().__init__()
        self._id = hotkey_id
        self._cb = callback

    def nativeEventFilter(self, eventType, message):
        if eventType in (b"windows_generic_MSG", b"windows_dispatcher_MSG"):
            try:
                from ctypes import wintypes
                msg = wintypes.MSG.from_address(int(message))
                if msg.message == 0x0312 and msg.wParam == self._id:
                    QTimer.singleShot(0, self._cb)
                    return True, 0
            except Exception:
                pass
        return False, 0


class ClickableSlider(QSlider):
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            ratio = max(0.0, min(1.0, event.position().x() / max(1.0, float(self.width()))))
            val = self.minimum() + round(ratio * (self.maximum() - self.minimum()))
            self.setValue(int(val))
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            ratio = max(0.0, min(1.0, event.position().x() / max(1.0, float(self.width()))))
            val = self.minimum() + round(ratio * (self.maximum() - self.minimum()))
            self.setValue(int(val))
            event.accept()
            return
        super().mouseMoveEvent(event)


class FrameLogoWidget(QWidget):
    def __init__(self, size: int = 34):
        super().__init__()
        self._th = THEMES["sakura"]
        self.setFixedSize(size, size)

    def set_theme(self, th: dict):
        self._th = th
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        s = float(min(self.width(), self.height()))
        r = QRectF(1.0, 1.0, s - 2.0, s - 2.0)

        p.setPen(QPen(QColor(self._th["border"]), 1.1))
        p.setBrush(QColor(self._th["pill"]))
        p.drawRoundedRect(r, s * 0.24, s * 0.24)

        back = QColor(self._th["muted"])
        back.setAlpha(115)
        p.setPen(QPen(back, s * 0.045, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawRoundedRect(QRectF(s * 0.21, s * 0.21, s * 0.44, s * 0.44), s * 0.08, s * 0.08)

        p.setPen(QPen(QColor(self._th["text"]), s * 0.055, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawRoundedRect(QRectF(s * 0.34, s * 0.34, s * 0.45, s * 0.45), s * 0.08, s * 0.08)

        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(self._th["accent"]))
        p.drawEllipse(QPointF(s * 0.67, s * 0.46), s * 0.06, s * 0.06)
        p.end()


class VectorIconButton(QPushButton):
    def __init__(self, icon_kind: str, size: int = 30, danger: bool = False):
        super().__init__()
        self.icon_kind = icon_kind
        self.danger = danger
        self._hovered = False
        self._fg = QColor("#351D28")
        self._bg = QColor("#FFFFFF")
        self._hov_bg = QColor("#F1D6E1")
        self._border = QColor("#E9CED9")
        self._accent = QColor("#D65A8A")
        self._frameless = icon_kind in ("min", "max", "restore", "close")
        self.setFixedSize(size, size)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def set_theme_colors(self, fg: str, bg: str, hov_bg: str, border: str, accent: str):
        self._fg = QColor(fg)
        self._bg = QColor(bg)
        self._hov_bg = QColor(hov_bg)
        self._border = QColor(border)
        self._accent = QColor(accent)
        self.update()

    def enterEvent(self, event):
        self._hovered = True
        self.update()

    def leaveEvent(self, event):
        self._hovered = False
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        r = QRectF(0.5, 0.5, self.width() - 1.0, self.height() - 1.0)
        checked = self.isCheckable() and self.isChecked()

        if self.danger and self._hovered:
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor("#EF4444"))
            p.drawRoundedRect(r, 9, 9)
            fg = QColor("#FFFFFF")
        elif checked:
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(self._accent)
            p.drawRoundedRect(r, 9, 9)
            fg = QColor("#FFFFFF")
        elif self._frameless:
            if self._hovered:
                p.setPen(Qt.PenStyle.NoPen)
                p.setBrush(self._hov_bg)
                p.drawRoundedRect(r, 9, 9)
            fg = self._fg
        else:
            p.setPen(QPen(self._border, 1.0))
            p.setBrush(self._hov_bg if self._hovered else self._bg)
            p.drawRoundedRect(r, 9, 9)
            fg = self._fg

        cx, cy = self.width() * 0.5, self.height() * 0.5
        pen = QPen(fg, 1.55, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        p.setPen(pen)
        p.setBrush(Qt.BrushStyle.NoBrush)

        k = self.icon_kind
        if k == "settings":
            p.drawLine(QPointF(cx - 6.0, cy - 3.2), QPointF(cx + 6.0, cy - 3.2))
            p.drawLine(QPointF(cx - 6.0, cy + 3.2), QPointF(cx + 6.0, cy + 3.2))
            p.setBrush(self._bg if not checked else self._accent)
            p.drawEllipse(QPointF(cx - 2.2, cy - 3.2), 2.2, 2.2)
            p.drawEllipse(QPointF(cx + 2.2, cy + 3.2), 2.2, 2.2)
        elif k == "min":
            p.drawLine(QPointF(cx - 5.0, cy + 0.5), QPointF(cx + 5.0, cy + 0.5))
        elif k == "max":
            p.drawRoundedRect(QRectF(cx - 4.6, cy - 4.6, 9.2, 9.2), 2.0, 2.0)
        elif k == "restore":
            p.drawRoundedRect(QRectF(cx - 5.2, cy - 3.2, 7.6, 7.6), 1.6, 1.6)
            path = QPainterPath()
            path.moveTo(cx - 2.4, cy - 3.2)
            path.lineTo(cx - 2.4, cy - 5.2)
            path.lineTo(cx + 4.8, cy - 5.2)
            path.lineTo(cx + 4.8, cy + 2.0)
            path.lineTo(cx + 2.6, cy + 2.0)
            p.drawPath(path)
        elif k == "close":
            p.drawLine(QPointF(cx - 4.4, cy - 4.4), QPointF(cx + 4.4, cy + 4.4))
            p.drawLine(QPointF(cx + 4.4, cy - 4.4), QPointF(cx - 4.4, cy + 4.4))
        elif k == "back":
            p.drawLine(QPointF(cx + 2.0, cy - 4.5), QPointF(cx - 2.5, cy))
            p.drawLine(QPointF(cx - 2.5, cy), QPointF(cx + 2.0, cy + 4.5))
        elif k == "camera":
            p.drawRoundedRect(QRectF(cx - 6.5, cy - 4.5, 13.0, 9.5), 2.5, 2.5)
            p.drawEllipse(QPointF(cx, cy + 0.2), 2.4, 2.4)
        elif k == "lock":
            p.drawRoundedRect(QRectF(cx - 4.6, cy - 0.6, 9.2, 6.4), 1.8, 1.8)
            shackle = QPainterPath()
            if checked:
                shackle.moveTo(cx - 2.8, cy - 0.6)
                shackle.lineTo(cx - 2.8, cy - 3.2)
                shackle.arcTo(QRectF(cx - 2.8, cy - 5.8, 5.6, 5.2), 180, -180)
                shackle.lineTo(cx + 2.8, cy - 0.6)
            else:
                shackle.moveTo(cx - 2.8, cy - 0.6)
                shackle.lineTo(cx - 2.8, cy - 3.4)
                shackle.arcTo(QRectF(cx - 2.8, cy - 6.0, 5.6, 5.2), 180, -155)
            p.drawPath(shackle)
        elif k in ("rot_l", "rot_r"):
            ar = QRectF(cx - 5.2, cy - 5.2, 10.4, 10.4)
            arc = QPainterPath()
            if k == "rot_l":
                arc.arcMoveTo(ar, 135)
                arc.arcTo(ar, 135, -270)
                p.drawPath(arc)
                p.drawLine(QPointF(cx - 3.7, cy - 3.7), QPointF(cx - 6.2, cy - 3.7))
                p.drawLine(QPointF(cx - 3.7, cy - 3.7), QPointF(cx - 3.7, cy - 6.4))
            else:
                arc.arcMoveTo(ar, 45)
                arc.arcTo(ar, 45, 270)
                p.drawPath(arc)
                p.drawLine(QPointF(cx + 3.7, cy - 3.7), QPointF(cx + 6.2, cy - 3.7))
                p.drawLine(QPointF(cx + 3.7, cy - 3.7), QPointF(cx + 3.7, cy - 6.4))
        p.end()


class CaptureOverlay(QWidget):
    captured = pyqtSignal(QPixmap)
    cancelled = pyqtSignal()

    def __init__(self, full_pixmap: QPixmap, accent: str, font_family: str, hint: str):
        super().__init__(None)
        self._pm = full_pixmap
        self._accent = QColor(accent)
        self._font = font_family
        self._hint = hint
        self._start: QPoint | None = None
        self._cur: QPoint | None = None
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setCursor(Qt.CursorShape.CrossCursor)
        screen = QApplication.primaryScreen()
        if screen:
            self.setGeometry(screen.geometry())

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
            self.cancelled.emit()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._start = event.pos()
            self._cur = event.pos()
            self.update()
        elif event.button() == Qt.MouseButton.RightButton:
            self.close()
            self.cancelled.emit()

    def mouseMoveEvent(self, event):
        if self._start is not None:
            self._cur = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self._start is not None:
            rect = QRect(self._start, event.pos()).normalized()
            self.close()
            if rect.width() >= 8 and rect.height() >= 8:
                dpr = self._pm.devicePixelRatio()
                sr = QRect(
                    int(rect.x() * dpr),
                    int(rect.y() * dpr),
                    int(rect.width() * dpr),
                    int(rect.height() * dpr),
                )
                cropped = self._pm.copy(sr)
                cropped.setDevicePixelRatio(dpr)
                self.captured.emit(cropped)
            else:
                self.cancelled.emit()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        p.drawPixmap(0, 0, self._pm)
        p.fillRect(self.rect(), QColor(10, 12, 18, 125))

        if self._start is not None and self._cur is not None:
            sel = QRect(self._start, self._cur).normalized()
            if sel.width() > 2 and sel.height() > 2:
                dpr = self._pm.devicePixelRatio()
                src = QRectF(sel.x() * dpr, sel.y() * dpr, sel.width() * dpr, sel.height() * dpr)
                p.drawPixmap(QRectF(sel), self._pm, src)
                p.setPen(QPen(self._accent, 2.0))
                p.setBrush(Qt.BrushStyle.NoBrush)
                p.drawRect(sel)

                badge = f"{sel.width()} × {sel.height()}"
                f = QFont(self._font, 8, QFont.Weight.DemiBold)
                f.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
                p.setFont(f)
                bw = p.fontMetrics().horizontalAdvance(badge) + 18
                bx = max(8, min(sel.left(), self.width() - bw - 8))
                by = sel.top() - 28 if sel.top() > 34 else sel.bottom() + 8
                br = QRectF(bx, by, bw, 22)
                p.setPen(Qt.PenStyle.NoPen)
                p.setBrush(QColor(20, 22, 30, 225))
                p.drawRoundedRect(br, 7, 7)
                p.setPen(QColor("#FFFFFF"))
                p.drawText(br, Qt.AlignmentFlag.AlignCenter, badge)
        else:
            f = QFont(self._font, 9, QFont.Weight.Medium)
            f.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
            p.setFont(f)
            tw = p.fontMetrics().horizontalAdvance(self._hint) + 32
            hr = QRectF((self.width() - tw) * 0.5, 28, tw, 34)
            p.setPen(QPen(QColor(255, 255, 255, 40), 1.0))
            p.setBrush(QColor(18, 20, 28, 215))
            p.drawRoundedRect(hr, 17, 17)
            p.setPen(QColor("#FFFFFF"))
            p.drawText(hr, Qt.AlignmentFlag.AlignCenter, self._hint)
        p.end()


class ColorSwatchButton(QPushButton):
    def __init__(self, hex_color: str):
        super().__init__()
        self.hex_color = hex_color
        self._hov = False
        self.setCheckable(True)
        self.setFixedSize(24, 24)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def enterEvent(self, event):
        self._hov = True
        self.update()

    def leaveEvent(self, event):
        self._hov = False
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        cx, cy = self.width() * 0.5, self.height() * 0.5
        col = QColor(self.hex_color)
        rad = 9.5 if (self.isChecked() or self._hov) else 8.5

        p.setPen(QPen(QColor(0, 0, 0, 45), 1.0))
        p.setBrush(col)
        p.drawEllipse(QPointF(cx, cy), rad, rad)

        if self.isChecked():
            ck_col = QColor("#181B24") if col.lightness() > 200 else QColor("#FFFFFF")
            p.setPen(QPen(ck_col, 1.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            p.setBrush(Qt.BrushStyle.NoBrush)
            path = QPainterPath()
            path.moveTo(cx - 3.4, cy + 0.1)
            path.lineTo(cx - 0.8, cy + 2.7)
            path.lineTo(cx + 3.6, cy - 2.5)
            p.drawPath(path)
        p.end()


class InlineTextInput(QLineEdit):
    cancelled = pyqtSignal()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.cancelled.emit()
            event.accept()
            return
        super().keyPressEvent(event)


def build_smooth_path(pts: list[QPoint]) -> QPainterPath:
    path = QPainterPath()
    if not pts:
        return path
    path.moveTo(QPointF(pts[0]))
    if len(pts) == 1:
        path.lineTo(QPointF(pts[0].x() + 0.5, pts[0].y() + 0.5))
        return path
    if len(pts) == 2:
        path.lineTo(QPointF(pts[1]))
        return path
    for i in range(1, len(pts) - 1):
        p_cur = QPointF(pts[i])
        p_nxt = QPointF(pts[i + 1])
        mid = QPointF((p_cur.x() + p_nxt.x()) * 0.5, (p_cur.y() + p_nxt.y()) * 0.5)
        path.quadTo(p_cur, mid)
    path.lineTo(QPointF(pts[-1]))
    return path


def annotation_bbox(a: dict, font_family: str) -> QRectF:
    k = a["kind"]
    if k in ("rect", "blur"):
        return QRectF(a["rect"].normalized()).adjusted(-6, -6, 6, 6)
    if k == "arrow":
        r = QRectF(QPointF(a["p1"]), QPointF(a["p2"])).normalized()
        return r.adjusted(-12, -12, 12, 12)
    if k in ("pen", "blur_brush"):
        pts = a.get("points") or []
        if not pts:
            return QRectF()
        xs = [p.x() for p in pts]
        ys = [p.y() for p in pts]
        pad = max(10.0, float(a.get("width", 5)))
        return QRectF(min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + pad * 2, max(ys) - min(ys) + pad * 2)
    if k == "text":
        pt = QPointF(a["p1"])
        f = QFont(font_family, max(11, int(a.get("width", 5)) * 2 + 6), QFont.Weight.DemiBold)
        from PyQt6.QtGui import QFontMetrics
        fm = QFontMetrics(f)
        tw = fm.horizontalAdvance(a["text"]) + 18
        th = fm.height() + 10
        return QRectF(pt.x(), pt.y() - th * 0.5, tw, th)
    return QRectF()


def offset_annotation(a: dict, dx: int, dy: int):
    k = a["kind"]
    if k in ("rect", "blur"):
        a["rect"].translate(dx, dy)
    elif k == "arrow":
        a["p1"] = QPoint(a["p1"].x() + dx, a["p1"].y() + dy)
        a["p2"] = QPoint(a["p2"].x() + dx, a["p2"].y() + dy)
    elif k in ("pen", "blur_brush"):
        a["points"] = [QPoint(p.x() + dx, p.y() + dy) for p in (a.get("points") or [])]
    elif k == "text":
        a["p1"] = QPoint(a["p1"].x() + dx, a["p1"].y() + dy)


def make_tool_cursor(kind: str, accent: str = "#D65A8A") -> QCursor:
    if kind == "none":
        return QCursor(Qt.CursorShape.OpenHandCursor)
    if kind == "select":
        return QCursor(Qt.CursorShape.ArrowCursor)
    if kind == "text":
        return QCursor(Qt.CursorShape.IBeamCursor)
    size = 28
    pm = QPixmap(size, size)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    cx = cy = size / 2.0
    if kind in ("blur_brush", "eraser"):
        p.setPen(QPen(QColor("#000000"), 2.4))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawEllipse(QPointF(cx, cy), 10.5, 10.5)
        p.setPen(QPen(QColor("#FFFFFF"), 1.3))
        p.drawEllipse(QPointF(cx, cy), 10.5, 10.5)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor("#EF4444" if kind == "eraser" else accent))
        p.drawEllipse(QPointF(cx, cy), 2.2, 2.2)
    elif kind == "pen":
        p.setPen(QPen(QColor("#000000"), 2.2))
        p.setBrush(QColor(accent))
        p.drawEllipse(QPointF(cx, cy), 4.5, 4.5)
        p.setPen(QPen(QColor("#FFFFFF"), 1.1))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawEllipse(QPointF(cx, cy), 4.5, 4.5)
    else:
        for col, w in ((QColor(0, 0, 0, 175), 3.0), (QColor("#FFFFFF"), 1.4)):
            p.setPen(QPen(col, w, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            p.drawLine(QPointF(cx - 9, cy), QPointF(cx - 3.5, cy))
            p.drawLine(QPointF(cx + 3.5, cy), QPointF(cx + 9, cy))
            p.drawLine(QPointF(cx, cy - 9), QPointF(cx, cy - 3.5))
            p.drawLine(QPointF(cx, cy + 3.5), QPointF(cx, cy + 9))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(accent))
        p.drawEllipse(QPointF(cx, cy), 2.0, 2.0)
    p.end()
    return QCursor(pm, int(cx), int(cy))


def smart_upscale_2x(pm: QPixmap) -> QPixmap:
    img = pm.toImage().convertToFormat(QImage.Format.Format_ARGB32_Premultiplied)
    w, h = img.width(), img.height()
    nw, nh = min(8000, w * 2), min(8000, h * 2)
    up = img.scaled(nw, nh, Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.SmoothTransformation)
    try:
        from PIL import Image, ImageFilter
        ptr = up.bits()
        ptr.setsize(up.sizeInBytes())
        pil = Image.frombuffer("RGBA", (nw, nh), bytes(ptr), "raw", "BGRA", 0, 1).copy()
        pil = pil.filter(ImageFilter.UnsharpMask(radius=1.2, percent=135, threshold=2))
        raw = pil.tobytes("raw", "BGRA")
        out = QImage(raw, nw, nh, QImage.Format.Format_ARGB32).copy()
        return QPixmap.fromImage(out)
    except Exception:
        return QPixmap.fromImage(up)


def render_styled_screenshot(
    src_pm: QPixmap,
    backdrop_key: str,
    padding: int,
    radius: int,
    shadow_strength: int,
    annotations: list[dict],
    font_family: str,
) -> QImage:
    base_img = src_pm.toImage().convertToFormat(QImage.Format.Format_ARGB32_Premultiplied)
    base_img.setDevicePixelRatio(1.0)
    sw, sh = base_img.width(), base_img.height()

    work = base_img.copy()
    has_blur_brush = any(a["kind"] == "blur_brush" for a in annotations)
    blurred_full = None
    if has_blur_brush:
        block = max(8, min(18, min(sw, sh) // 36))
        small = base_img.scaled(
            max(1, sw // block),
            max(1, sh // block),
            Qt.AspectRatioMode.IgnoreAspectRatio,
            Qt.TransformationMode.FastTransformation,
        )
        blurred_full = small.scaled(
            sw,
            sh,
            Qt.AspectRatioMode.IgnoreAspectRatio,
            Qt.TransformationMode.FastTransformation,
        )

    wp = QPainter(work)
    wp.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    for a in annotations:
        kind = a["kind"]
        if kind == "blur":
            r = a["rect"].normalized().intersected(QRect(0, 0, sw, sh))
            if r.width() > 3 and r.height() > 3:
                patch = work.copy(r)
                block = max(6, min(18, min(r.width(), r.height()) // 4))
                small = patch.scaled(
                    max(1, r.width() // block),
                    max(1, r.height() // block),
                    Qt.AspectRatioMode.IgnoreAspectRatio,
                    Qt.TransformationMode.FastTransformation,
                )
                pixelated = small.scaled(
                    r.width(),
                    r.height(),
                    Qt.AspectRatioMode.IgnoreAspectRatio,
                    Qt.TransformationMode.FastTransformation,
                )
                wp.drawImage(r.topLeft(), pixelated)
        elif kind == "blur_brush" and blurred_full is not None:
            pts = a.get("points") or []
            if pts:
                path = build_smooth_path(pts)
                stroker = QPainterPathStroker()
                stroker.setWidth(max(12.0, float(a.get("width", 22)) * 1.8))
                stroker.setCapStyle(Qt.PenCapStyle.RoundCap)
                stroker.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
                clip_p = stroker.createStroke(path)
                wp.save()
                wp.setClipPath(clip_p)
                wp.drawImage(0, 0, blurred_full)
                wp.restore()
        elif kind == "pen":
            pts = a.get("points") or []
            if pts:
                path = build_smooth_path(pts)
                lw = max(1.5, float(a.get("width", 5)))
                wp.setPen(QPen(QColor(a["color"]), lw, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
                wp.setBrush(Qt.BrushStyle.NoBrush)
                wp.drawPath(path)
        elif kind == "rect":
            r = a["rect"].normalized()
            lw = max(1.5, float(a.get("width", 4)))
            wp.setPen(QPen(QColor(a["color"]), lw, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            wp.setBrush(Qt.BrushStyle.NoBrush)
            wp.drawRoundedRect(QRectF(r), 6.0, 6.0)
        elif kind == "arrow":
            p1, p2 = QPointF(a["p1"]), QPointF(a["p2"])
            col = QColor(a["color"])
            lw = max(2.0, float(a.get("width", 4)))
            angle = math.atan2(p2.y() - p1.y(), p2.x() - p1.x())
            dist = math.hypot(p2.x() - p1.x(), p2.y() - p1.y())
            head = max(12.0, lw * 3.2)
            if dist > head * 0.7:
                shaft_end = QPointF(p2.x() - head * 0.68 * math.cos(angle), p2.y() - head * 0.68 * math.sin(angle))
                wp.setPen(QPen(col, lw, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
                wp.drawLine(p1, shaft_end)
            a1 = QPointF(p2.x() - head * math.cos(angle - 0.42), p2.y() - head * math.sin(angle - 0.42))
            a2 = QPointF(p2.x() - head * math.cos(angle + 0.42), p2.y() - head * math.sin(angle + 0.42))
            path = QPainterPath()
            path.moveTo(p2)
            path.lineTo(a1)
            path.lineTo(a2)
            path.closeSubpath()
            wp.setPen(Qt.PenStyle.NoPen)
            wp.setBrush(col)
            wp.drawPath(path)
        elif kind == "text":
            pt = QPointF(a["p1"])
            f = QFont(font_family, max(11, int(a.get("width", 5)) * 2 + 6), QFont.Weight.DemiBold)
            f.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
            wp.setFont(f)
            fm = wp.fontMetrics()
            tw = fm.horizontalAdvance(a["text"]) + 18
            th = fm.height() + 10
            tr = QRectF(pt.x(), pt.y() - th * 0.5, tw, th)
            wp.setPen(Qt.PenStyle.NoPen)
            wp.setBrush(QColor(16, 18, 26, 200))
            wp.drawRoundedRect(tr, 8.0, 8.0)
            wp.setPen(QColor(a["color"]))
            wp.drawText(tr, Qt.AlignmentFlag.AlignCenter, a["text"])
    wp.end()

    bd = next((b for b in BACKDROPS if b[0] == backdrop_key), BACKDROPS[0])
    pad = 0 if bd[0] == "transparent" and shadow_strength == 0 else padding
    out_w = sw + pad * 2
    out_h = sh + pad * 2

    out = QImage(out_w, out_h, QImage.Format.Format_ARGB32_Premultiplied)
    out.fill(Qt.GlobalColor.transparent)
    p = QPainter(out)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

    if bd[3] is not None:
        grad = QLinearGradient(0, 0, out_w, out_h)
        grad.setColorAt(0.0, QColor(bd[3]))
        grad.setColorAt(1.0, QColor(bd[4]))
        p.fillRect(0, 0, out_w, out_h, grad)

    card_rect = QRectF(pad, pad, sw, sh)
    rad = float(min(radius, sw // 3, sh // 3))

    if shadow_strength > 0 and pad >= 8:
        layers = 12
        max_spread = min(pad * 0.78, shadow_strength * 0.42)
        for i in range(layers, 0, -1):
            frac = i / layers
            spread = max_spread * frac
            alpha = int((shadow_strength * 0.30) * ((1.0 - frac * 0.88) ** 2))
            if alpha <= 0:
                continue
            sr = card_rect.adjusted(-spread * 0.45, spread * 0.18, spread * 0.45, spread * 0.82)
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor(12, 10, 18, alpha))
            p.drawRoundedRect(sr, rad + spread * 0.22, rad + spread * 0.22)

    clip = QPainterPath()
    clip.addRoundedRect(card_rect, rad, rad)
    p.save()
    p.setClipPath(clip)
    p.drawImage(card_rect.topLeft(), work)
    p.restore()

    if bd[3] is not None and rad > 0:
        p.setPen(QPen(QColor(255, 255, 255, 42), 1.0))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawRoundedRect(card_rect, rad, rad)
    p.end()
    return out


class ShotCanvas(QWidget):
    changed = pyqtSignal()
    zoom_changed = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.src_pixmap: QPixmap | None = None
        self.backdrop_key = "transparent"
        self.padding = 0
        self.radius = 0
        self.shadow = 0
        self.stroke_width = 5
        self.tool = "none"
        self.anno_color = "#D65A8A"
        self.font_family = "Unbounded"
        self.theme = THEMES["sakura"]
        self.empty_title = ""
        self.empty_sub = ""
        self.annotations: list[dict] = []
        self.selected_idx: int | None = None
        self._drag_anno_last: QPoint | None = None
        self._crop_rect: QRect | None = None
        self._crop_history: list[QPixmap] = []
        self._draft: dict | None = None
        self._erasing = False
        self._cached_img: QImage | None = None
        self._base_pm: QPixmap | None = None
        self._scaled_cache: tuple[int, int, QPixmap] | None = None
        self._img_rect = QRectF()
        self.zoom = 1.0
        self._auto_fit = True
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._pan_start: QPointF | None = None
        self._text_edit: InlineTextInput | None = None
        self.setMouseTracking(True)

    def invalidate(self):
        self._cached_img = None
        self._base_pm = None
        self._scaled_cache = None
        self.update()

    def cancel_inline_text(self) -> bool:
        if self._text_edit is not None:
            ed = self._text_edit
            self._text_edit = None
            ed.hide()
            ed.deleteLater()
            return True
        return False

    def delete_selected(self) -> bool:
        if self.selected_idx is not None and 0 <= self.selected_idx < len(self.annotations):
            self.annotations.pop(self.selected_idx)
            self.selected_idx = None
            self.invalidate()
            self.changed.emit()
            return True
        return False

    def reset_view(self):
        self._auto_fit = True
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._scaled_cache = None
        self.update()
        self.zoom_changed.emit(int(round(self._effective_zoom() * 100)))

    def set_zoom(self, z: float):
        self._auto_fit = False
        self.zoom = max(0.2, min(4.0, z))
        self._scaled_cache = None
        self.update()
        self.zoom_changed.emit(int(round(self.zoom * 100)))

    def _effective_zoom(self) -> float:
        img = self._ensure_rendered()
        if img is None:
            return 1.0
        if self._auto_fit:
            avail = self.rect().adjusted(20, 16, -20, -16)
            return min(avail.width() / max(1, img.width()), avail.height() / max(1, img.height()), 1.0)
        return self.zoom

    def _ensure_rendered(self) -> QImage | None:
        if self.src_pixmap is None:
            return None
        if self._cached_img is None:
            self._cached_img = render_styled_screenshot(
                self.src_pixmap,
                self.backdrop_key,
                self.padding,
                self.radius,
                self.shadow,
                self.annotations,
                self.font_family,
            )
            self._scaled_cache = None
            self._base_pm = QPixmap.fromImage(self._cached_img)
        return self._cached_img

    def _source_to_widget(self, pt: QPointF) -> QPointF:
        img = self._ensure_rendered()
        if img is None or img.width() <= 0:
            return QPointF(0, 0)
        pad = 0 if (self.backdrop_key == "transparent" and self.shadow == 0) else self.padding
        sx = self._img_rect.width() / img.width()
        sy = self._img_rect.height() / img.height()
        return QPointF(self._img_rect.left() + (pt.x() + pad) * sx, self._img_rect.top() + (pt.y() + pad) * sy)

    def _widget_to_source(self, pos: QPointF) -> QPoint:
        if self.src_pixmap is None or self._img_rect.width() <= 1:
            return QPoint(0, 0)
        img = self._ensure_rendered()
        if img is None:
            return QPoint(0, 0)
        sx = img.width() / self._img_rect.width()
        sy = img.height() / self._img_rect.height()
        pad = 0 if (self.backdrop_key == "transparent" and self.shadow == 0) else self.padding
        x = int((pos.x() - self._img_rect.left()) * sx - pad)
        y = int((pos.y() - self._img_rect.top()) * sy - pad)
        return QPoint(x, y)

    def _open_inline_text(self, widget_pos: QPointF, src_pt: QPoint):
        if self._text_edit is not None:
            self._text_edit.deleteLater()
            self._text_edit = None
        th = self.theme
        ed = InlineTextInput(self)
        win = self.window()
        ed.setPlaceholderText(win._tr("text_ph") if hasattr(win, "_tr") else "Text...")
        ew, eh = 196, 32
        ex = int(max(8, min(widget_pos.x(), self.width() - ew - 8)))
        ey = int(max(8, min(widget_pos.y() - eh * 0.5, self.height() - eh - 8)))
        ed.setGeometry(ex, ey, ew, eh)
        ed.setStyleSheet(
            f"QLineEdit {{ background: {th['window']}; color: {th['text']}; "
            f"border: 1.5px solid {th['accent']}; border-radius: 10px; padding: 0px 10px; "
            f"font-family: '{self.font_family}', 'Segoe UI'; font-size: 11px; font-weight: 600; }}"
        )

        def _commit():
            txt = ed.text().strip()
            if txt:
                self.annotations.append({
                    "kind": "text",
                    "p1": src_pt,
                    "text": txt,
                    "color": self.anno_color,
                    "width": self.stroke_width,
                })
                self.invalidate()
                self.changed.emit()
            if self._text_edit is ed:
                self._text_edit = None
            ed.deleteLater()

        def _cancel():
            self.cancel_inline_text()

        ed.returnPressed.connect(_commit)
        ed.cancelled.connect(_cancel)
        ed.editingFinished.connect(_cancel)
        self._text_edit = ed
        ed.show()
        ed.setFocus()

    def _hit_test_annotation(self, pt: QPoint) -> int | None:
        hit_r = max(14.0, self.stroke_width * 2.2)
        for i in range(len(self.annotations) - 1, -1, -1):
            a = self.annotations[i]
            k = a["kind"]
            if k in ("pen", "blur_brush"):
                for p0 in a.get("points") or []:
                    if math.hypot(p0.x() - pt.x(), p0.y() - pt.y()) <= hit_r:
                        return i
            elif k in ("rect", "blur"):
                r = a["rect"].normalized().adjusted(-int(hit_r), -int(hit_r), int(hit_r), int(hit_r))
                if r.contains(pt):
                    return i
            elif k == "arrow":
                p1, p2 = a["p1"], a["p2"]
                dx, dy = p2.x() - p1.x(), p2.y() - p1.y()
                l2 = dx * dx + dy * dy
                t = max(0.0, min(1.0, ((pt.x() - p1.x()) * dx + (pt.y() - p1.y()) * dy) / max(1.0, l2)))
                px, py = p1.x() + t * dx, p1.y() + t * dy
                if math.hypot(pt.x() - px, pt.y() - py) <= hit_r:
                    return i
            elif k == "text":
                bb = annotation_bbox(a, self.font_family).adjusted(-8, -8, 8, 8)
                if bb.contains(QPointF(pt)):
                    return i
        return None

    def _erase_at(self, pt: QPoint) -> bool:
        idx = self._hit_test_annotation(pt)
        if idx is not None:
            self.annotations.pop(idx)
            if self.selected_idx == idx:
                self.selected_idx = None
            self.invalidate()
            self.changed.emit()
            return True
        return False

    def wheelEvent(self, event):
        if self.src_pixmap is None:
            return
        cur = self._effective_zoom()
        factor = 1.14 if event.angleDelta().y() > 0 else (1.0 / 1.14)
        self.set_zoom(cur * factor)
        event.accept()

    def mousePressEvent(self, event):
        if self.src_pixmap is None:
            return
        if event.button() in (Qt.MouseButton.MiddleButton, Qt.MouseButton.RightButton) or (
            event.button() == Qt.MouseButton.LeftButton and self.tool == "none"
        ):
            self._pan_start = event.position()
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
            return
        if event.button() != Qt.MouseButton.LeftButton:
            return
        pt = self._widget_to_source(event.position())
        if self.tool == "select":
            idx = self._hit_test_annotation(pt)
            self.selected_idx = idx
            self._drag_anno_last = pt if idx is not None else None
            self.update()
            return
        if self.tool == "crop":
            self.selected_idx = None
            self._crop_rect = QRect(pt, pt)
            self.update()
            return
        self.selected_idx = None
        if self.tool == "text":
            self._open_inline_text(event.position(), pt)
            return
        if self.tool == "eraser":
            self._erasing = True
            self._erase_at(pt)
            return
        if self.tool in ("rect", "blur"):
            self._draft = {"kind": self.tool, "rect": QRect(pt, pt), "color": self.anno_color, "width": self.stroke_width}
        elif self.tool == "blur_brush":
            self._draft = {"kind": "blur_brush", "points": [pt], "width": self.stroke_width}
        elif self.tool == "pen":
            self._draft = {"kind": "pen", "points": [pt], "color": self.anno_color, "width": self.stroke_width}
        elif self.tool == "arrow":
            self._draft = {"kind": "arrow", "p1": pt, "p2": pt, "color": self.anno_color, "width": self.stroke_width}
        self.update()

    def mouseMoveEvent(self, event):
        if self._pan_start is not None:
            delta = event.position() - self._pan_start
            self._pan_start = event.position()
            self.pan_x += delta.x()
            self.pan_y += delta.y()
            self.update()
            return
        if self._drag_anno_last is not None and self.selected_idx is not None:
            pt = self._widget_to_source(event.position())
            dx, dy = pt.x() - self._drag_anno_last.x(), pt.y() - self._drag_anno_last.y()
            if dx != 0 or dy != 0:
                offset_annotation(self.annotations[self.selected_idx], dx, dy)
                self._drag_anno_last = pt
                self.invalidate()
            return
        if self._crop_rect is not None:
            self._crop_rect.setBottomRight(self._widget_to_source(event.position()))
            self.update()
            return
        if self._erasing:
            self._erase_at(self._widget_to_source(event.position()))
            return
        if self._draft is None:
            return
        pt = self._widget_to_source(event.position())
        if self._draft["kind"] in ("rect", "blur"):
            self._draft["rect"].setBottomRight(pt)
        elif self._draft["kind"] in ("blur_brush", "pen"):
            pts = self._draft["points"]
            if not pts or (pt - pts[-1]).manhattanLength() >= 4:
                pts.append(pt)
        elif self._draft["kind"] == "arrow":
            self._draft["p2"] = pt
        self.update()

    def mouseReleaseEvent(self, event):
        if self._pan_start is not None:
            self._pan_start = None
            self.setCursor(make_tool_cursor(self.tool, self.anno_color))
            return
        if self._drag_anno_last is not None:
            self._drag_anno_last = None
            return
        if self._crop_rect is not None and event.button() == Qt.MouseButton.LeftButton:
            cr = self._crop_rect.normalized()
            self._crop_rect = None
            if self.src_pixmap is not None:
                bounds = QRect(0, 0, self.src_pixmap.width(), self.src_pixmap.height())
                cr = cr.intersected(bounds)
                if cr.width() >= 12 and cr.height() >= 12:
                    self._crop_history.append(self.src_pixmap)
                    self.src_pixmap = self.src_pixmap.copy(cr)
                    for a in self.annotations:
                        offset_annotation(a, -cr.x(), -cr.y())
                    self.invalidate()
                    self.reset_view()
                    win = self.window()
                    if hasattr(win, "lbl_dim"):
                        win.lbl_dim.setText(f"FRAME  ·  {self.src_pixmap.width()} × {self.src_pixmap.height()} px")
                    self.changed.emit()
            self.update()
            return
        if self._erasing:
            self._erasing = False
            return
        if self._draft is not None and event.button() == Qt.MouseButton.LeftButton:
            self.annotations.append(self._draft)
            self._draft = None
            self.invalidate()
            self.changed.emit()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

        if self.src_pixmap is None:
            r = self.rect().adjusted(28, 28, -28, -28)
            p.setPen(QPen(QColor(self.theme["border"]), 1.5, Qt.PenStyle.DashLine))
            p.setBrush(QColor(self.theme["sidebar"]))
            p.drawRoundedRect(QRectF(r), 18, 18)

            es = 54.0
            ex = r.center().x() - es * 0.5
            ey = r.center().y() - 70.0
            p.setPen(QPen(QColor(self.theme["border"]), 1.2))
            p.setBrush(QColor(self.theme["pill"]))
            p.drawRoundedRect(QRectF(ex, ey, es, es), es * 0.24, es * 0.24)
            back_c = QColor(self.theme["muted"])
            back_c.setAlpha(115)
            p.setPen(QPen(back_c, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            p.setBrush(Qt.BrushStyle.NoBrush)
            p.drawRoundedRect(QRectF(ex + es * 0.21, ey + es * 0.21, es * 0.44, es * 0.44), 4.5, 4.5)
            p.setPen(QPen(QColor(self.theme["text"]), 2.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            p.drawRoundedRect(QRectF(ex + es * 0.34, ey + es * 0.34, es * 0.45, es * 0.45), 4.5, 4.5)
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor(self.theme["accent"]))
            p.drawEllipse(QPointF(ex + es * 0.67, ey + es * 0.46), 3.2, 3.2)

            ft = QFont(self.font_family, 11, QFont.Weight.DemiBold)
            ft.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
            p.setFont(ft)
            p.setPen(QColor(self.theme["text"]))
            p.drawText(QRectF(r.left(), r.center().y() - 4, r.width(), 24), Qt.AlignmentFlag.AlignCenter, self.empty_title)

            fs = QFont(self.font_family, 8)
            fs.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
            p.setFont(fs)
            p.setPen(QColor(self.theme["muted"]))
            p.drawText(QRectF(r.left(), r.center().y() + 24, r.width(), 20), Qt.AlignmentFlag.AlignCenter, self.empty_sub)
            p.end()
            return

        img = self._ensure_rendered()
        if img is None:
            p.end()
            return

        scale = self._effective_zoom()
        dw = max(1, int(round(img.width() * scale)))
        dh = max(1, int(round(img.height() * scale)))
        dx = int(round((self.width() - dw) * 0.5 + self.pan_x))
        dy = int(round((self.height() - dh) * 0.5 + self.pan_y))
        self._img_rect = QRectF(dx, dy, dw, dh)

        if self.backdrop_key == "transparent":
            p.save()
            clip = QPainterPath()
            clip.addRoundedRect(self._img_rect, 10, 10)
            p.setClipPath(clip)
            sq = 10
            c1, c2 = QColor(200, 200, 208, 60), QColor(140, 140, 150, 40)
            for yy in range(dy, dy + dh + sq, sq):
                for xx in range(dx, dx + dw + sq, sq):
                    p.fillRect(xx, yy, sq, sq, c1 if ((xx // sq + yy // sq) & 1) == 0 else c2)
            p.restore()

        if self._base_pm is not None:
            vis = self._img_rect.intersected(QRectF(self.rect()))
            if vis.width() > 0 and vis.height() > 0:
                sx = img.width() / max(1.0, self._img_rect.width())
                sy = img.height() / max(1.0, self._img_rect.height())
                src_r = QRectF(
                    (vis.left() - self._img_rect.left()) * sx,
                    (vis.top() - self._img_rect.top()) * sy,
                    vis.width() * sx,
                    vis.height() * sy,
                )
                p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, scale < 1.0)
                p.drawPixmap(vis, self._base_pm, src_r)

        if self._draft is not None:
            d = self._draft
            dk = d["kind"]
            if dk == "pen":
                pts = [self._source_to_widget(QPointF(pt)) for pt in (d.get("points") or [])]
                if pts:
                    path = QPainterPath()
                    path.moveTo(pts[0])
                    for i in range(1, len(pts) - 1):
                        mid = QPointF((pts[i].x() + pts[i + 1].x()) * 0.5, (pts[i].y() + pts[i + 1].y()) * 0.5)
                        path.quadTo(pts[i], mid)
                    path.lineTo(pts[-1])
                    lw = max(1.5, float(d.get("width", 5)) * scale)
                    p.setPen(QPen(QColor(d["color"]), lw, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
                    p.setBrush(Qt.BrushStyle.NoBrush)
                    p.drawPath(path)
            elif dk == "blur_brush":
                pts = [self._source_to_widget(QPointF(pt)) for pt in (d.get("points") or [])]
                if pts:
                    path = QPainterPath()
                    path.moveTo(pts[0])
                    for i in range(1, len(pts) - 1):
                        mid = QPointF((pts[i].x() + pts[i + 1].x()) * 0.5, (pts[i].y() + pts[i + 1].y()) * 0.5)
                        path.quadTo(pts[i], mid)
                    path.lineTo(pts[-1])
                    lw = max(10.0, float(d.get("width", 18)) * 1.8 * scale)
                    p.setPen(QPen(QColor(180, 185, 200, 140), lw, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
                    p.setBrush(Qt.BrushStyle.NoBrush)
                    p.drawPath(path)
            elif dk in ("rect", "blur"):
                r = d["rect"].normalized()
                wr = QRectF(self._source_to_widget(QPointF(r.topLeft())), self._source_to_widget(QPointF(r.bottomRight()))).normalized()
                if dk == "blur":
                    p.setPen(QPen(QColor(self.theme["accent"]), 1.5, Qt.PenStyle.DashLine))
                    p.setBrush(QColor(180, 185, 200, 110))
                    p.drawRect(wr)
                else:
                    lw = max(1.5, float(d.get("width", 4)) * scale)
                    p.setPen(QPen(QColor(d["color"]), lw, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
                    p.setBrush(Qt.BrushStyle.NoBrush)
                    p.drawRoundedRect(wr, 6.0 * scale, 6.0 * scale)
            elif dk == "arrow":
                p1 = self._source_to_widget(QPointF(d["p1"]))
                p2 = self._source_to_widget(QPointF(d["p2"]))
                col = QColor(d["color"])
                lw = max(2.0, float(d.get("width", 4)) * scale)
                angle = math.atan2(p2.y() - p1.y(), p2.x() - p1.x())
                dist = math.hypot(p2.x() - p1.x(), p2.y() - p1.y())
                head = max(10.0, lw * 3.2)
                if dist > head * 0.7:
                    se = QPointF(p2.x() - head * 0.68 * math.cos(angle), p2.y() - head * 0.68 * math.sin(angle))
                    p.setPen(QPen(col, lw, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
                    p.drawLine(p1, se)
                a1 = QPointF(p2.x() - head * math.cos(angle - 0.42), p2.y() - head * math.sin(angle - 0.42))
                a2 = QPointF(p2.x() - head * math.cos(angle + 0.42), p2.y() - head * math.sin(angle + 0.42))
                ap = QPainterPath()
                ap.moveTo(p2)
                ap.lineTo(a1)
                ap.lineTo(a2)
                ap.closeSubpath()
                p.setPen(Qt.PenStyle.NoPen)
                p.setBrush(col)
                p.drawPath(ap)

        if self.selected_idx is not None and 0 <= self.selected_idx < len(self.annotations):
            bb = annotation_bbox(self.annotations[self.selected_idx], self.font_family)
            if not bb.isNull():
                tl = self._source_to_widget(bb.topLeft())
                br = self._source_to_widget(bb.bottomRight())
                sr = QRectF(tl, br).normalized()
                p.setPen(QPen(QColor(self.theme["accent"]), 1.6, Qt.PenStyle.DashLine))
                p.setBrush(Qt.BrushStyle.NoBrush)
                p.drawRoundedRect(sr, 6, 6)

        if self._crop_rect is not None:
            cr = self._crop_rect.normalized()
            tl = self._source_to_widget(QPointF(cr.topLeft()))
            br = self._source_to_widget(QPointF(cr.bottomRight()))
            wr = QRectF(tl, br).normalized()
            p.setPen(QPen(QColor(self.theme["accent"]), 2.0))
            p.setBrush(QColor(self.theme["accent"] + "28" if len(self.theme["accent"]) == 7 else "#D65A8A28"))
            p.drawRect(wr)
        p.end()


class FrameStudio(QWidget):
    def __init__(self, fonts: list[str]):
        super().__init__()
        self.fonts = fonts
        self.cfg = load_json(CONFIG_PATH, {})
        self.theme_key = self.cfg.get("theme", "sakura")
        if self.theme_key not in THEMES:
            self.theme_key = "sakura"
        self.font_family = self.cfg.get("font", "Unbounded")
        if self.font_family not in fonts:
            self.font_family = fonts[0]
        self.font_family = ensure_font_loaded(self.font_family)
        self.lang = self.cfg.get("lang", "ru")
        if self.lang not in STRINGS:
            self.lang = "ru"

        self._is_max = False
        self._drag_pos: QPoint | None = None
        self._overlay: CaptureOverlay | None = None
        self._toast_timer = QTimer(self)
        self._toast_timer.setSingleShot(True)
        self._toast_timer.timeout.connect(self._clear_status)

        self.setWindowTitle("Frame")
        icon_p = os.path.join(APP_DIR, "icon.png")
        if os.path.exists(icon_p):
            self.setWindowIcon(QIcon(icon_p))
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(1120, 700)
        self.setMinimumSize(860, 540)

        self._build_ui()
        self._setup_shortcuts()
        self._setup_tray()
        self._apply_language()
        self._apply_theme()

        self.setWindowOpacity(0.0)
        self._fade = QPropertyAnimation(self, b"windowOpacity")
        self._fade.setDuration(200)
        self._fade.setStartValue(0.0)
        self._fade.setEndValue(1.0)
        self._fade.setEasingCurve(QEasingCurve.Type.OutCubic)
        QTimer.singleShot(10, self._fade.start)

    def _tr(self, key: str) -> str:
        return STRINGS[self.lang][key]

    def _build_ui(self):
        self.outer = QVBoxLayout(self)
        self.outer.setContentsMargins(10, 10, 10, 10)

        self.shell = QFrame()
        self.shell.setObjectName("shell")
        self.outer.addWidget(self.shell)

        shell_lay = QHBoxLayout(self.shell)
        shell_lay.setContentsMargins(0, 0, 0, 0)
        shell_lay.setSpacing(0)

        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(256)
        sb = QVBoxLayout(self.sidebar)
        sb.setContentsMargins(14, 16, 14, 12)
        sb.setSpacing(10)

        brand_row = QHBoxLayout()
        brand_row.setContentsMargins(0, 0, 0, 2)
        brand_row.setSpacing(0)
        self.logo_widget = FrameLogoWidget(34)
        brand_row.addWidget(self.logo_widget)
        brand_row.addStretch(1)
        sb.addLayout(brand_row)

        sb_scroll = QScrollArea()
        sb_scroll.setWidgetResizable(True)
        sb_scroll.setFrameShape(QFrame.Shape.NoFrame)
        sb_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        sb_scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        sb_scroll.viewport().setObjectName("sbVp")
        sb_scroll.viewport().setStyleSheet("QWidget#sbVp { background: transparent; }")

        sb_inner = QWidget()
        sb_inner.setObjectName("sbInner")
        sb_inner.setStyleSheet("QWidget#sbInner { background: transparent; }")
        si = QVBoxLayout(sb_inner)
        si.setContentsMargins(0, 4, 2, 4)
        si.setSpacing(12)

        self.lbl_sec_bd = QLabel("ФОН СКРИНШОТА")
        self.lbl_sec_bd.setObjectName("sectionLabel")
        si.addWidget(self.lbl_sec_bd)

        bd_grid = QGridLayout()
        bd_grid.setSpacing(6)
        self.bd_btns: dict[str, QPushButton] = {}
        for idx, (bk, ru, en, c1, c2) in enumerate(BACKDROPS):
            b = QPushButton(ru)
            b.setObjectName("miniCard")
            b.setCheckable(True)
            b.setChecked(bk == "transparent")
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda ch, k=bk: self._set_backdrop(k))
            self.bd_btns[bk] = b
            bd_grid.addWidget(b, idx // 2, idx % 2)
        si.addLayout(bd_grid)

        self.lbl_sec_st = QLabel("ОФОРМЛЕНИЕ")
        self.lbl_sec_st.setObjectName("sectionLabel")
        si.addWidget(self.lbl_sec_st)

        self.lbl_pad = QLabel("Отступ: 0px")
        self.lbl_pad.setObjectName("meta")
        si.addWidget(self.lbl_pad)
        self.sld_pad = ClickableSlider(Qt.Orientation.Horizontal)
        self.sld_pad.setRange(0, 120)
        self.sld_pad.setValue(0)
        self.sld_pad.valueChanged.connect(self._on_style_slider)
        si.addWidget(self.sld_pad)

        self.lbl_rad = QLabel("Скругление: 0px")
        self.lbl_rad.setObjectName("meta")
        si.addWidget(self.lbl_rad)
        self.sld_rad = ClickableSlider(Qt.Orientation.Horizontal)
        self.sld_rad.setRange(0, 40)
        self.sld_rad.setValue(0)
        self.sld_rad.valueChanged.connect(self._on_style_slider)
        si.addWidget(self.sld_rad)

        self.lbl_shd = QLabel("Тень: 0%")
        self.lbl_shd.setObjectName("meta")
        si.addWidget(self.lbl_shd)
        self.sld_shd = ClickableSlider(Qt.Orientation.Horizontal)
        self.sld_shd.setRange(0, 100)
        self.sld_shd.setValue(0)
        self.sld_shd.valueChanged.connect(self._on_style_slider)
        si.addWidget(self.sld_shd)

        self.lbl_sec_rsz = QLabel("РАЗМЕР ИЗОБРАЖЕНИЯ")
        self.lbl_sec_rsz.setObjectName("sectionLabel")
        si.addWidget(self.lbl_sec_rsz)

        rsz_row = QHBoxLayout()
        rsz_row.setSpacing(4)
        self._syncing_rsz = False
        self.inp_w = QLineEdit()
        self.inp_w.setObjectName("dimInput")
        self.inp_w.setPlaceholderText("W")
        self.inp_w.setFixedHeight(26)
        self.inp_w.textEdited.connect(self._on_w_edited)
        self.inp_w.returnPressed.connect(self._apply_resize)
        rsz_row.addWidget(self.inp_w, 1)

        lbl_x = QLabel("×")
        lbl_x.setObjectName("meta")
        rsz_row.addWidget(lbl_x)

        self.inp_h = QLineEdit()
        self.inp_h.setObjectName("dimInput")
        self.inp_h.setPlaceholderText("H")
        self.inp_h.setFixedHeight(26)
        self.inp_h.textEdited.connect(self._on_h_edited)
        self.inp_h.returnPressed.connect(self._apply_resize)
        rsz_row.addWidget(self.inp_h, 1)

        self.btn_lock_ar = VectorIconButton("lock", 26)
        self.btn_lock_ar.setCheckable(True)
        self.btn_lock_ar.setChecked(True)
        self.btn_lock_ar.setToolTip("Сохранять пропорции / Keep aspect ratio")
        rsz_row.addWidget(self.btn_lock_ar)

        self.btn_rsz_ok = QPushButton("Ок")
        self.btn_rsz_ok.setObjectName("miniCard")
        self.btn_rsz_ok.setFixedHeight(26)
        self.btn_rsz_ok.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_rsz_ok.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_rsz_ok.clicked.connect(self._apply_resize)
        rsz_row.addWidget(self.btn_rsz_ok)
        si.addLayout(rsz_row)

        xform_row = QHBoxLayout()
        xform_row.setSpacing(6)
        self.btn_rot_l = VectorIconButton("rot_l", 30)
        self.btn_rot_l.setToolTip("-90°")
        self.btn_rot_l.clicked.connect(lambda: self._rotate_image(-90))
        xform_row.addWidget(self.btn_rot_l)

        self.btn_rot_r = VectorIconButton("rot_r", 30)
        self.btn_rot_r.setToolTip("+90°")
        self.btn_rot_r.clicked.connect(lambda: self._rotate_image(90))
        xform_row.addWidget(self.btn_rot_r)

        self.btn_upscale = QPushButton("2× HD")
        self.btn_upscale.setObjectName("miniCard")
        self.btn_upscale.setFixedHeight(30)
        self.btn_upscale.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_upscale.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_upscale.clicked.connect(self._upscale_2x)
        xform_row.addWidget(self.btn_upscale, 1)
        si.addLayout(xform_row)

        self.lbl_sec_tl = QLabel("ИНСТРУМЕНТЫ")
        self.lbl_sec_tl.setObjectName("sectionLabel")
        si.addWidget(self.lbl_sec_tl)

        tl_grid = QGridLayout()
        tl_grid.setSpacing(6)
        self.tool_btns: dict[str, QPushButton] = {}
        for idx, tk in enumerate(("none", "select", "crop", "pen", "arrow", "rect", "blur_brush", "blur", "text", "eraser")):
            b = QPushButton(tk)
            b.setObjectName("miniCard")
            b.setCheckable(True)
            b.setChecked(tk == "none")
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda ch, k=tk: self._set_tool(k))
            self.tool_btns[tk] = b
            tl_grid.addWidget(b, idx // 2, idx % 2)
        si.addLayout(tl_grid)

        self.lbl_thick = QLabel("Толщина: 5px")
        self.lbl_thick.setObjectName("meta")
        si.addWidget(self.lbl_thick)
        self.sld_thick = ClickableSlider(Qt.Orientation.Horizontal)
        self.sld_thick.setRange(2, 28)
        self.sld_thick.setValue(5)
        self.sld_thick.valueChanged.connect(self._on_thick_slider)
        si.addWidget(self.sld_thick)

        self.lbl_sec_col = QLabel("ЦВЕТ АННОТАЦИЙ")
        self.lbl_sec_col.setObjectName("sectionLabel")
        si.addWidget(self.lbl_sec_col)

        col_row = QHBoxLayout()
        col_row.setSpacing(5)
        self.col_btns: dict[str, ColorSwatchButton] = {}
        for hx in ANNO_COLORS:
            cb = ColorSwatchButton(hx)
            cb.setChecked(hx == "#D65A8A")
            cb.clicked.connect(lambda ch, c=hx: self._set_anno_color(c))
            self.col_btns[hx] = cb
            col_row.addWidget(cb)
        col_row.addStretch(1)
        si.addLayout(col_row)

        undo_row = QHBoxLayout()
        undo_row.setSpacing(6)
        self.btn_undo = QPushButton("Отменить")
        self.btn_undo.setObjectName("miniCard")
        self.btn_undo.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_undo.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_undo.clicked.connect(self._undo_anno)
        undo_row.addWidget(self.btn_undo)

        self.btn_clear_anno = QPushButton("Сброс")
        self.btn_clear_anno.setObjectName("miniCard")
        self.btn_clear_anno.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_clear_anno.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_clear_anno.clicked.connect(self._clear_annos)
        undo_row.addWidget(self.btn_clear_anno)
        si.addLayout(undo_row)

        si.addStretch(1)
        sb_scroll.setWidget(sb_inner)
        sb.addWidget(sb_scroll, 1)

        shell_lay.addWidget(self.sidebar)

        right = QWidget()
        right.setObjectName("editorArea")
        rl = QVBoxLayout(right)
        rl.setContentsMargins(0, 0, 0, 0)
        rl.setSpacing(0)

        self.topbar = QFrame()
        self.topbar.setObjectName("topbar")
        self.topbar.setFixedHeight(50)
        tb = QHBoxLayout(self.topbar)
        tb.setContentsMargins(16, 10, 14, 0)
        tb.setSpacing(6)

        self.btn_area = QPushButton("Область")
        self.btn_area.setObjectName("accentBtn")
        self.btn_area.setFixedHeight(30)
        self.btn_area.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_area.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_area.clicked.connect(self.capture_area)
        tb.addWidget(self.btn_area)

        self.btn_full = QPushButton("Весь экран")
        self.btn_full.setObjectName("pillBtn")
        self.btn_full.setFixedHeight(30)
        self.btn_full.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_full.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_full.clicked.connect(self.capture_fullscreen)
        tb.addWidget(self.btn_full)

        self.btn_clip = QPushButton("Из буфера")
        self.btn_clip.setObjectName("pillBtn")
        self.btn_clip.setFixedHeight(30)
        self.btn_clip.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_clip.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_clip.clicked.connect(self.paste_from_clipboard)
        tb.addWidget(self.btn_clip)

        tb.addStretch(1)

        self.btn_copy = QPushButton("Копировать")
        self.btn_copy.setObjectName("pillBtn")
        self.btn_copy.setFixedHeight(30)
        self.btn_copy.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_copy.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_copy.clicked.connect(self.copy_result)
        tb.addWidget(self.btn_copy)

        self.btn_save = QPushButton("Сохранить PNG")
        self.btn_save.setObjectName("pillBtn")
        self.btn_save.setFixedHeight(30)
        self.btn_save.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_save.clicked.connect(self.save_png)
        tb.addWidget(self.btn_save)

        self.btn_settings = VectorIconButton("settings", 30)
        self.btn_settings.setCheckable(True)
        self.btn_settings.clicked.connect(self._toggle_settings)
        tb.addWidget(self.btn_settings)

        tb.addSpacing(6)
        self.btn_min = VectorIconButton("min", 30)
        self.btn_min.clicked.connect(self.showMinimized)
        tb.addWidget(self.btn_min)

        self.btn_max = VectorIconButton("max", 30)
        self.btn_max.clicked.connect(self._toggle_maximize)
        tb.addWidget(self.btn_max)

        self.btn_close = VectorIconButton("close", 30, danger=True)
        self.btn_close.clicked.connect(self.hide_to_tray)
        tb.addWidget(self.btn_close)

        rl.addWidget(self.topbar)

        self.stack = QStackedWidget()
        self.canvas = ShotCanvas()
        self.canvas.zoom_changed.connect(self._on_zoom_changed)
        self.stack.addWidget(self.canvas)
        self.stack.addWidget(self._build_settings_page())
        rl.addWidget(self.stack, 1)

        self.lbl_status = QLabel("", self.canvas)
        self.lbl_status.setObjectName("statusBadge")
        self.lbl_status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_status.setVisible(False)

        foot = QHBoxLayout()
        foot.setContentsMargins(18, 0, 5, 6)
        foot.setSpacing(6)
        self.lbl_dim = QLabel("FRAME  ·  Alt+Shift+S")
        self.lbl_dim.setObjectName("meta")
        foot.addWidget(self.lbl_dim)
        foot.addStretch(1)

        self.btn_z_out = QPushButton("−")
        self.btn_z_out.setObjectName("zoomBtn")
        self.btn_z_out.setFixedSize(24, 22)
        self.btn_z_out.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_z_out.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_z_out.clicked.connect(lambda: self.canvas.set_zoom(self.canvas._effective_zoom() / 1.2))
        foot.addWidget(self.btn_z_out)

        self.lbl_zoom = QLabel("100%")
        self.lbl_zoom.setObjectName("meta")
        self.lbl_zoom.setFixedWidth(40)
        self.lbl_zoom.setAlignment(Qt.AlignmentFlag.AlignCenter)
        foot.addWidget(self.lbl_zoom)

        self.btn_z_in = QPushButton("+")
        self.btn_z_in.setObjectName("zoomBtn")
        self.btn_z_in.setFixedSize(24, 22)
        self.btn_z_in.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_z_in.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_z_in.clicked.connect(lambda: self.canvas.set_zoom(self.canvas._effective_zoom() * 1.2))
        foot.addWidget(self.btn_z_in)

        self.btn_z_fit = QPushButton("Вписать")
        self.btn_z_fit.setObjectName("zoomBtn")
        self.btn_z_fit.setFixedHeight(22)
        self.btn_z_fit.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_z_fit.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_z_fit.clicked.connect(self.canvas.reset_view)
        foot.addWidget(self.btn_z_fit)

        foot.addSpacing(4)
        self.grip = QSizeGrip(self)
        self.grip.setFixedSize(14, 14)
        foot.addWidget(self.grip, 0, Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignRight)
        rl.addLayout(foot)

        shell_lay.addWidget(right, 1)

        self._vec_btns = [
            self.btn_lock_ar,
            self.btn_rot_l,
            self.btn_rot_r,
            self.btn_settings,
            self.btn_min,
            self.btn_max,
            self.btn_close,
            self.btn_back,
        ]

    def _build_settings_page(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        scroll.viewport().setObjectName("setVp")
        scroll.viewport().setStyleSheet("QWidget#setVp { background: transparent; }")

        page = QWidget()
        page.setObjectName("setPage")
        page.setStyleSheet("QWidget#setPage { background: transparent; }")
        lay = QVBoxLayout(page)
        lay.setContentsMargins(36, 16, 36, 20)
        lay.setSpacing(14)

        hdr = QHBoxLayout()
        self.btn_back = VectorIconButton("back", 30)
        self.btn_back.clicked.connect(lambda: self._set_settings_open(False))
        hdr.addWidget(self.btn_back)
        hdr.addSpacing(8)
        self.lbl_set_h = QLabel("Настройки")
        self.lbl_set_h.setObjectName("settingsTitle")
        hdr.addWidget(self.lbl_set_h)
        hdr.addStretch(1)
        lay.addLayout(hdr)

        self.lbl_sec_th = QLabel("ТЕМА ОФОРМЛЕНИЯ")
        self.lbl_sec_th.setObjectName("sectionLabel")
        lay.addWidget(self.lbl_sec_th)

        th_grid = QGridLayout()
        th_grid.setSpacing(8)
        self.theme_btns: dict[str, QPushButton] = {}
        for idx, (k, v) in enumerate(THEMES.items()):
            b = QPushButton(v["name_ru"])
            b.setObjectName("choiceCard")
            b.setCheckable(True)
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda ch, tk=k: self._set_theme(tk))
            self.theme_btns[k] = b
            th_grid.addWidget(b, idx // 3, idx % 3)
        lay.addLayout(th_grid)

        self.lbl_sec_f = QLabel("ШРИФТ")
        self.lbl_sec_f.setObjectName("sectionLabel")
        lay.addWidget(self.lbl_sec_f)

        f_grid = QGridLayout()
        f_grid.setSpacing(8)
        self.font_btns: dict[str, QPushButton] = {}
        for idx, fam in enumerate(self.fonts):
            b = QPushButton(fam)
            b.setObjectName("choiceCard")
            b.setCheckable(True)
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda ch, fm=fam: self._set_font(fm))
            self.font_btns[fam] = b
            f_grid.addWidget(b, idx // 3, idx % 3)
        lay.addLayout(f_grid)

        self.lbl_sec_lang = QLabel("ЯЗЫК / LANGUAGE")
        self.lbl_sec_lang.setObjectName("sectionLabel")
        lay.addWidget(self.lbl_sec_lang)

        lr = QHBoxLayout()
        lr.setSpacing(8)
        self.btn_lang_ru = QPushButton("Русский")
        self.btn_lang_ru.setObjectName("choiceCard")
        self.btn_lang_ru.setCheckable(True)
        self.btn_lang_ru.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_lang_ru.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_lang_ru.clicked.connect(lambda: self._set_lang("ru"))
        lr.addWidget(self.btn_lang_ru)

        self.btn_lang_en = QPushButton("English")
        self.btn_lang_en.setObjectName("choiceCard")
        self.btn_lang_en.setCheckable(True)
        self.btn_lang_en.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_lang_en.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_lang_en.clicked.connect(lambda: self._set_lang("en"))
        lr.addWidget(self.btn_lang_en)
        lr.addStretch(1)
        lay.addLayout(lr)

        lay.addStretch(1)
        scroll.setWidget(page)
        return scroll

    def _setup_shortcuts(self):
        QShortcut(QKeySequence("Ctrl+C"), self, self.copy_result)
        QShortcut(QKeySequence("Ctrl+S"), self, self.save_png)
        QShortcut(QKeySequence("Ctrl+V"), self, self.paste_from_clipboard)
        QShortcut(QKeySequence("Ctrl+Z"), self, self._undo_anno)
        QShortcut(QKeySequence("Ctrl+,"), self, self._toggle_settings)
        QShortcut(QKeySequence("Escape"), self, self._on_escape)
        QShortcut(QKeySequence("Delete"), self, self.canvas.delete_selected)
        QShortcut(QKeySequence("Backspace"), self, self._on_backspace)

    def _on_escape(self):
        if self.canvas.cancel_inline_text():
            return
        if self.canvas._crop_rect is not None:
            self.canvas._crop_rect = None
            self.canvas.update()
            return
        if self.canvas.selected_idx is not None:
            self.canvas.selected_idx = None
            self.canvas.update()
            return
        if self.stack.currentIndex() == 1:
            self._set_settings_open(False)

    def _on_backspace(self):
        if self.canvas._text_edit is None:
            self.canvas.delete_selected()

    def _setup_tray(self):
        self.tray = QSystemTrayIcon(self)
        icon_p = os.path.join(APP_DIR, "icon.png")
        if os.path.exists(icon_p):
            self.tray.setIcon(QIcon(icon_p))
        self.tray.setToolTip("FRAME — Screenshot Studio (Alt+Shift+S)")
        self.tray.activated.connect(self._on_tray_click)
        self._rebuild_tray_menu()
        self.tray.show()

    def _rebuild_tray_menu(self):
        menu = QMenu()
        a_cap = QAction(self._tr("tray_capture"), self)
        a_cap.triggered.connect(self.capture_area)
        a_open = QAction(self._tr("tray_open"), self)
        a_open.triggered.connect(self.show_window)
        a_exit = QAction(self._tr("tray_exit"), self)
        a_exit.triggered.connect(self.quit_app)
        menu.addAction(a_cap)
        menu.addAction(a_open)
        menu.addSeparator()
        menu.addAction(a_exit)
        self.tray.setContextMenu(menu)

    def _on_tray_click(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.show_window()

    def show_window(self):
        self.show()
        self.raise_()
        self.activateWindow()

    def hide_to_tray(self):
        self.hide()
        QTimer.singleShot(250, _trim_memory)

    def quit_app(self):
        self.tray.hide()
        QApplication.quit()

    def _animate_fade(self, widget: QWidget, duration: int = 170):
        eff = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(eff)
        anim = QPropertyAnimation(eff, b"opacity", widget)
        anim.setDuration(duration)
        anim.setStartValue(0.2)
        anim.setEndValue(1.0)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.finished.connect(lambda: widget.setGraphicsEffect(None))
        anim.start()
        widget._active_fade = anim

    def _on_zoom_changed(self, pct: int):
        self.lbl_zoom.setText(f"{pct}%")

    def _show_status(self, msg: str):
        self.lbl_status.setText(msg)
        self.lbl_status.adjustSize()
        tw = self.lbl_status.width() + 24
        th = 28
        self.lbl_status.setGeometry(
            int((self.canvas.width() - tw) * 0.5),
            max(12, self.canvas.height() - th - 16),
            tw,
            th,
        )
        self.lbl_status.raise_()
        self.lbl_status.setVisible(True)
        self._animate_fade(self.lbl_status, 150)
        self._toast_timer.start(2200)

    def _clear_status(self):
        self.lbl_status.setVisible(False)

    def _set_backdrop(self, key: str):
        self.canvas.backdrop_key = key
        for bk, b in self.bd_btns.items():
            b.setChecked(bk == key)
        if key != "transparent" and self.sld_pad.value() == 0:
            self.sld_pad.setValue(40)
            self.sld_rad.setValue(14)
            self.sld_shd.setValue(36)
        elif key == "transparent" and self.sld_pad.value() > 0:
            self.sld_pad.setValue(0)
            self.sld_rad.setValue(0)
            self.sld_shd.setValue(0)
        self.canvas.invalidate()

    def _on_thick_slider(self, val: int):
        self.canvas.stroke_width = val
        self.lbl_thick.setText(f"{self._tr('thickness')}: {val}px")

    def _on_style_slider(self):
        self.canvas.padding = self.sld_pad.value()
        self.canvas.radius = self.sld_rad.value()
        self.canvas.shadow = self.sld_shd.value()
        self.lbl_pad.setText(f"{self._tr('padding')}: {self.canvas.padding}px")
        self.lbl_rad.setText(f"{self._tr('radius')}: {self.canvas.radius}px")
        self.lbl_shd.setText(f"{self._tr('shadow')}: {self.canvas.shadow}%")
        self.canvas.invalidate()

    def _set_tool(self, key: str):
        self.canvas.tool = key
        for tk, b in self.tool_btns.items():
            b.setChecked(tk == key)
        self.canvas.setCursor(make_tool_cursor(key, self.canvas.anno_color))

    def _set_anno_color(self, hx: str):
        self.canvas.anno_color = hx
        for c, b in self.col_btns.items():
            b.setChecked(c == hx)
        self.canvas.setCursor(make_tool_cursor(self.canvas.tool, hx))

    def _rotate_image(self, angle: int):
        if self.canvas.src_pixmap is None:
            return
        from PyQt6.QtGui import QTransform
        self.canvas._crop_history.append(self.canvas.src_pixmap)
        self.canvas.src_pixmap = self.canvas.src_pixmap.transformed(
            QTransform().rotate(angle), Qt.TransformationMode.SmoothTransformation
        )
        self.canvas.annotations.clear()
        self.canvas.selected_idx = None
        self.canvas.invalidate()
        self.canvas.reset_view()
        self._sync_dim_fields()

    def _upscale_2x(self):
        if self.canvas.src_pixmap is None:
            return
        ow, oh = self.canvas.src_pixmap.width(), self.canvas.src_pixmap.height()
        if ow >= 6000 or oh >= 6000:
            return
        self.canvas._crop_history.append(self.canvas.src_pixmap)
        self.canvas.src_pixmap = smart_upscale_2x(self.canvas.src_pixmap)
        nw, nh = self.canvas.src_pixmap.width(), self.canvas.src_pixmap.height()
        sx, sy = nw / max(1, ow), nh / max(1, oh)
        for a in self.canvas.annotations:
            k = a["kind"]
            if k in ("rect", "blur"):
                r = a["rect"]
                a["rect"] = QRect(int(r.x() * sx), int(r.y() * sy), int(r.width() * sx), int(r.height() * sy))
            elif k == "arrow":
                a["p1"] = QPoint(int(a["p1"].x() * sx), int(a["p1"].y() * sy))
                a["p2"] = QPoint(int(a["p2"].x() * sx), int(a["p2"].y() * sy))
            elif k in ("pen", "blur_brush"):
                a["points"] = [QPoint(int(p.x() * sx), int(p.y() * sy)) for p in (a.get("points") or [])]
            elif k == "text":
                a["p1"] = QPoint(int(a["p1"].x() * sx), int(a["p1"].y() * sy))
        self.canvas.invalidate()
        self.canvas.reset_view()
        self._sync_dim_fields()
        self._show_status(self._tr("upscale_done"))

    def _undo_anno(self):
        if self.canvas.annotations:
            self.canvas.annotations.pop()
            self.canvas.selected_idx = None
            self.canvas.invalidate()
        elif self.canvas._crop_history:
            self.canvas.src_pixmap = self.canvas._crop_history.pop()
            self.canvas.invalidate()
            self.canvas.reset_view()
            self.lbl_dim.setText(f"FRAME  ·  {self.canvas.src_pixmap.width()} × {self.canvas.src_pixmap.height()} px")

    def _clear_annos(self):
        if self.canvas.annotations:
            self.canvas.annotations.clear()
            self.canvas.invalidate()

    def capture_area(self):
        self._was_visible = self.isVisible()
        self.hide()
        QApplication.processEvents()
        QTimer.singleShot(160, self._begin_area_capture)

    def _begin_area_capture(self):
        screen = QApplication.primaryScreen()
        if not screen:
            self.show_window()
            return
        full_pm = screen.grabWindow(0)
        th = THEMES[self.theme_key]
        self._overlay = CaptureOverlay(full_pm, th["accent"], self.font_family, self._tr("overlay_hint"))
        self._overlay.captured.connect(self._on_captured)
        self._overlay.cancelled.connect(self._on_capture_cancelled)
        self._overlay.showFullScreen()
        self._overlay.raise_()
        self._overlay.activateWindow()

    def capture_fullscreen(self):
        self.hide()
        QApplication.processEvents()
        QTimer.singleShot(160, self._grab_full_now)

    def _grab_full_now(self):
        screen = QApplication.primaryScreen()
        if screen:
            self._on_captured(screen.grabWindow(0))
        else:
            self.show_window()

    def _sync_dim_fields(self):
        if self.canvas.src_pixmap is None:
            return
        w, h = self.canvas.src_pixmap.width(), self.canvas.src_pixmap.height()
        self._syncing_rsz = True
        self.inp_w.setText(str(w))
        self.inp_h.setText(str(h))
        self._syncing_rsz = False
        self.lbl_dim.setText(f"FRAME  ·  {w} × {h} px")

    def _on_w_edited(self, txt: str):
        if self._syncing_rsz or not self.btn_lock_ar.isChecked() or self.canvas.src_pixmap is None:
            return
        try:
            nw = int(txt)
            ow, oh = self.canvas.src_pixmap.width(), self.canvas.src_pixmap.height()
            if nw > 0 and ow > 0:
                self._syncing_rsz = True
                self.inp_h.setText(str(max(1, int(round(nw * oh / ow)))))
                self._syncing_rsz = False
        except ValueError:
            pass

    def _on_h_edited(self, txt: str):
        if self._syncing_rsz or not self.btn_lock_ar.isChecked() or self.canvas.src_pixmap is None:
            return
        try:
            nh = int(txt)
            ow, oh = self.canvas.src_pixmap.width(), self.canvas.src_pixmap.height()
            if nh > 0 and oh > 0:
                self._syncing_rsz = True
                self.inp_w.setText(str(max(1, int(round(nh * ow / oh)))))
                self._syncing_rsz = False
        except ValueError:
            pass

    def _apply_resize(self):
        if self.canvas.src_pixmap is None:
            return
        try:
            nw = max(16, min(8000, int(self.inp_w.text().strip())))
            nh = max(16, min(8000, int(self.inp_h.text().strip())))
        except ValueError:
            self._sync_dim_fields()
            return
        ow, oh = self.canvas.src_pixmap.width(), self.canvas.src_pixmap.height()
        if nw == ow and nh == oh:
            return
        self.canvas._crop_history.append(self.canvas.src_pixmap)
        sx, sy = nw / max(1, ow), nh / max(1, oh)
        img = self.canvas.src_pixmap.toImage().scaled(
            nw, nh, Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.SmoothTransformation
        )
        self.canvas.src_pixmap = QPixmap.fromImage(img)
        for a in self.canvas.annotations:
            k = a["kind"]
            if k in ("rect", "blur"):
                r = a["rect"]
                a["rect"] = QRect(int(r.x() * sx), int(r.y() * sy), int(r.width() * sx), int(r.height() * sy))
            elif k == "arrow":
                a["p1"] = QPoint(int(a["p1"].x() * sx), int(a["p1"].y() * sy))
                a["p2"] = QPoint(int(a["p2"].x() * sx), int(a["p2"].y() * sy))
            elif k in ("pen", "blur_brush"):
                a["points"] = [QPoint(int(p.x() * sx), int(p.y() * sy)) for p in (a.get("points") or [])]
            elif k == "text":
                a["p1"] = QPoint(int(a["p1"].x() * sx), int(a["p1"].y() * sy))
        self.canvas.invalidate()
        self.canvas.reset_view()
        self._sync_dim_fields()

    def _on_captured(self, pm: QPixmap):
        self._overlay = None
        self.canvas.src_pixmap = pm
        self.canvas.annotations.clear()
        self.canvas.invalidate()
        self._set_settings_open(False)
        self._sync_dim_fields()
        self.show_window()
        QTimer.singleShot(25, self.canvas.reset_view)
        self._animate_fade(self.canvas, 180)

    def _on_capture_cancelled(self):
        self._overlay = None
        if getattr(self, "_was_visible", True):
            self.show_window()

    def paste_from_clipboard(self):
        cb = QApplication.clipboard()
        pm = cb.pixmap()
        if not pm.isNull():
            self._on_captured(pm)

    def copy_result(self):
        img = self.canvas._ensure_rendered()
        if img is None:
            return
        QApplication.clipboard().setImage(img)
        self._show_status(self._tr("copied"))

    def save_png(self):
        img = self.canvas._ensure_rendered()
        if img is None:
            return
        default_name = f"frame_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        path, _ = QFileDialog.getSaveFileName(self, self._tr("save"), default_name, "PNG (*.png)")
        if path:
            img.save(path, "PNG")
            self._show_status(self._tr("saved"))

    def _toggle_settings(self):
        self._set_settings_open(self.stack.currentIndex() == 0)

    def _set_settings_open(self, open_: bool):
        target_idx = 1 if open_ else 0
        if self.stack.currentIndex() != target_idx:
            self.stack.setCurrentIndex(target_idx)
            self._animate_fade(self.stack.currentWidget(), 170)
        self.btn_settings.setChecked(open_)

    def _toggle_maximize(self):
        if self._is_max:
            self._is_max = False
            self.outer.setContentsMargins(10, 10, 10, 10)
            self.btn_max.icon_kind = "max"
            self.grip.setVisible(True)
            self.showNormal()
        else:
            self._is_max = True
            self.outer.setContentsMargins(0, 0, 0, 0)
            self.btn_max.icon_kind = "restore"
            self.grip.setVisible(False)
            self.showMaximized()
        self._apply_theme()

    def _set_theme(self, key: str):
        self.theme_key = key
        self._apply_theme()
        self._save_cfg()

    def _set_font(self, fam: str):
        self.font_family = ensure_font_loaded(fam)
        self._apply_theme()
        self._save_cfg()

    def _set_lang(self, lang: str):
        if lang in STRINGS:
            self.lang = lang
            self._apply_language()
            self._rebuild_tray_menu()
            self._save_cfg()

    def _save_cfg(self):
        save_json(CONFIG_PATH, {"theme": self.theme_key, "font": self.font_family, "lang": self.lang})

    def _apply_language(self):
        self.btn_area.setText(self._tr("capture_area"))
        self.btn_full.setText(self._tr("capture_full"))
        self.btn_clip.setText(self._tr("from_clip"))
        self.btn_copy.setText(self._tr("copy"))
        self.btn_save.setText(self._tr("save"))
        self.btn_undo.setText(self._tr("undo"))
        self.btn_clear_anno.setText(self._tr("clear_anno"))
        self.btn_z_fit.setText(self._tr("fit"))
        self.lbl_sec_bd.setText(self._tr("sec_backdrop"))
        self.lbl_sec_st.setText(self._tr("sec_style"))
        self.lbl_sec_rsz.setText(self._tr("sec_resize"))
        self.btn_rsz_ok.setText(self._tr("apply"))
        self.lbl_sec_tl.setText(self._tr("sec_tools"))
        self.lbl_sec_col.setText(self._tr("sec_color"))
        self.lbl_set_h.setText(self._tr("settings"))
        self.lbl_sec_th.setText(self._tr("sec_theme"))
        self.lbl_sec_f.setText(self._tr("sec_font"))
        self.lbl_sec_lang.setText(self._tr("sec_lang"))
        self.btn_lang_ru.setChecked(self.lang == "ru")
        self.btn_lang_en.setChecked(self.lang == "en")
        self.canvas.empty_title = self._tr("empty_title")
        self.canvas.empty_sub = self._tr("empty_sub")
        for bk, ru, en, _, _ in BACKDROPS:
            self.bd_btns[bk].setText(ru if self.lang == "ru" else en)
        for tk, b in self.tool_btns.items():
            b.setText(self._tr(f"tool_{tk}"))
        name_key = "name_ru" if self.lang == "ru" else "name_en"
        for tk, b in self.theme_btns.items():
            b.setText(THEMES[tk][name_key])
        self._on_style_slider()
        self._on_thick_slider(self.sld_thick.value())

    def _apply_theme(self):
        th = THEMES[self.theme_key]
        rad = 0 if self._is_max else 18
        shell_border = "none" if self._is_max else f"1px solid {th['border']}"

        app = QApplication.instance()
        if app:
            f_ui = QFont(self.font_family, 10)
            f_ui.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
            f_ui.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
            app.setFont(f_ui)

        self.canvas.theme = th
        self.canvas.font_family = self.font_family
        self.canvas.invalidate()

        for tk, b in self.theme_btns.items():
            b.setChecked(tk == self.theme_key)
        for fm, b in self.font_btns.items():
            b.setChecked(fm == self.font_family)
        for vb in self._vec_btns:
            vb.set_theme_colors(th["text"], th["pill"], th["card_hov"], th["border"], th["accent"])
        if hasattr(self, "logo_widget"):
            self.logo_widget.set_theme(th)

        self.setStyleSheet(
            f"""
            QWidget {{
                font-family: '{self.font_family}', 'Segoe UI', sans-serif;
                color: {th['text']};
            }}
            QFrame#shell {{
                background-color: {th['window']};
                border: {shell_border};
                border-radius: {rad}px;
            }}
            QFrame#sidebar {{
                background-color: {th['sidebar']};
                border-top-left-radius: {rad}px;
                border-bottom-left-radius: {rad}px;
                border-right: 1px solid {th['border']};
            }}
            QLabel#kanjiBadge {{
                background-color: {th['accent']};
                color: #FFFFFF;
                border-radius: 8px;
                font-size: 13px;
                font-weight: 700;
            }}
            QLabel#brandLetter {{
                font-size: 12px;
                font-weight: 700;
                color: {th['text']};
                background: transparent;
            }}
            QLabel#settingsTitle {{
                font-size: 15px;
                font-weight: 700;
                color: {th['text']};
                background: transparent;
            }}
            QLabel#sectionLabel {{
                font-size: 10px;
                font-weight: 600;
                letter-spacing: 0.8px;
                color: {th['muted']};
                background: transparent;
            }}
            QLabel#meta {{
                font-size: 10px;
                color: {th['muted']};
                background: transparent;
            }}
            QLabel#statusBadge {{
                background-color: {th['accent']};
                color: #FFFFFF;
                border-radius: 8px;
                padding: 4px 10px;
                font-size: 10px;
                font-weight: 600;
            }}
            QPushButton#accentBtn {{
                background-color: {th['accent']};
                border: 1px solid {th['accent']};
                border-radius: 9px;
                color: #FFFFFF;
                font-size: 10px;
                font-weight: 600;
                padding: 0px 14px;
            }}
            QPushButton#accentBtn:hover {{
                opacity: 0.9;
            }}
            QPushButton#pillBtn {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 9px;
                color: {th['text']};
                font-size: 10px;
                padding: 0px 12px;
            }}
            QPushButton#pillBtn:hover {{
                background-color: {th['card_hov']};
            }}
            QPushButton#zoomBtn {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 7px;
                color: {th['text']};
                font-size: 9.5px;
                padding: 0px 8px;
            }}
            QPushButton#zoomBtn:hover {{
                background-color: {th['card_hov']};
            }}
            QPushButton#miniCard {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 9px;
                padding: 6px 8px;
                font-size: 10px;
                font-weight: 500;
                color: {th['text']};
            }}
            QPushButton#miniCard:hover {{
                background-color: {th['card_hov']};
            }}
            QPushButton#miniCard:checked {{
                background-color: {th['accent']};
                border-color: {th['accent']};
                color: #FFFFFF;
            }}
            QLineEdit#dimInput {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 7px;
                padding: 0px 6px;
                font-size: 10px;
                color: {th['text']};
            }}
            QLineEdit#dimInput:focus {{
                border-color: {th['accent']};
            }}
            QPushButton#choiceCard {{
                background-color: {th['pill']};
                border: 1px solid {th['border']};
                border-radius: 11px;
                padding: 8px 14px;
                min-height: 20px;
                font-size: 10px;
                font-weight: 500;
                color: {th['text']};
            }}
            QPushButton#choiceCard:hover {{
                background-color: {th['card_hov']};
            }}
            QPushButton#choiceCard:checked {{
                background-color: {th['accent']};
                border-color: {th['accent']};
                color: #FFFFFF;
            }}
            QSlider::groove:horizontal {{
                height: 5px;
                background: {th['border']};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {th['accent']};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {th['accent']};
                width: 14px;
                height: 14px;
                margin: -5px 0;
                border-radius: 7px;
            }}
            QScrollBar:vertical {{
                background: transparent;
                width: 5px;
                margin: 0px;
            }}
            QScrollBar::handle:vertical {{
                background: {th['border']};
                border-radius: 2px;
                min-height: 24px;
            }}
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
                background: transparent;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
                background: transparent;
            }}
            """
        )

        for w in self.findChildren((QPushButton, QLabel, QLineEdit)):
            wf = w.font()
            wf.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
            wf.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
            w.setFont(wf)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and not self._is_max:
            if event.position().y() <= 54:
                self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
                event.accept()

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        self._drag_pos = None

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and event.position().y() <= 54:
            self._toggle_maximize()


def main():
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("MrNeoner.FRAME.Screenshot.1")
    except Exception:
        pass
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    icon_p = os.path.join(APP_DIR, "icon.png")
    if os.path.exists(icon_p):
        app.setWindowIcon(QIcon(icon_p))

    fonts = discover_fonts()
    win = FrameStudio(fonts)

    HOTKEY_ID = 4242
    ctypes.windll.user32.RegisterHotKey(None, HOTKEY_ID, 0x0001 | 0x0004, 0x53)
    hk_filter = HotkeyFilter(HOTKEY_ID, win.capture_area)
    app.installNativeEventFilter(hk_filter)

    win.show()
    try:
        sys.exit(app.exec())
    finally:
        ctypes.windll.user32.UnregisterHotKey(None, HOTKEY_ID)


if __name__ == "__main__":
    main()
