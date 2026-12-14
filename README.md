<div align="center">

<img src="icon.png" width="76" alt="Frame">

# Frame

Минималистичная студия скриншотов и аннотаций для Windows.  
[Скачать v1.0.0](https://github.com/MrNeoner/Frame/releases/latest/download/Frame_Setup.exe) · [Все релизы](https://github.com/MrNeoner/Frame/releases) · [English version](#english)

<br>

<img src="docs/editor.png" width="840" alt="Frame Editor">

</div>

---

## Скачать

Автономный установщик Windows (`Frame_Setup.exe`, ~20 МБ, не требует Python):

- [Скачать Frame v1.0.0 для Windows](https://github.com/MrNeoner/Frame/releases/latest/download/Frame_Setup.exe)
- [Все релизы](https://github.com/MrNeoner/Frame/releases)

Установщик добавляет **Frame** в поиск Windows (`Win -> Frame`) и опционально включает автозапуск в трее.

## Возможности

- **Быстрый захват экрана** — выделение произвольной области по глобальному хоткею `Alt + Shift + S`, снимок всего экрана или мгновенная вставка картинки из буфера обмена (`Ctrl + V`).
- **Оформление скриншотов** — чистый скрин по умолчанию (без фона и отступов), 8 фонов-градиентов, кликабельные слайдеры отступа, скругления углов и мягкой тени.
- **Инструменты аннотаций** — плавная кисть Безье, острые векторные стрелки, рамки, блюр кистью и блоком для скрытия личных данных, встроенный inline-текст (`Esc` для отмены), выбор с перетаскиванием и удалением (`Delete`), ластик и обрезка (`Crop`).
- **Трансформация и качество** — прямое изменение размера `W × H` с блокировкой пропорций, поворот на `±90°`, бесплатный оффлайн-апскейлер **`2× HD`**, плавный зум (`20%–400%`) без лагов и панорамирование.
- **Шесть тем и типографика** — Сакура, Керамика, Тёплый крем, Матча, Эспрессо и Сумерки; 6 встроенных шрифтов (`Unbounded`, `Onest`, `Manrope`, `Inter`, `Montserrat`, `JetBrains Mono`) со сглаживанием FreeType и адаптивный логотип, подстраивающийся под тему.
- **Два языка интерфейса** — мгновенное переключение между русским и английским.

## Скриншоты

<div align="center">
<table>
  <tr>
    <td align="center"><img src="docs/canvas.png" width="420" alt="Canvas & Zoom"><br><sub>Рабочая область и зум (Матча)</sub></td>
    <td align="center"><img src="docs/settings.png" width="420" alt="Settings"><br><sub>Настройки тем, шрифтов и языка (Тёплый крем)</sub></td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/sidebar.png" width="240" alt="Tools Sidebar"><br><sub>Панель инструментов, размер W×H, поворот и 2× HD</sub></td>
  </tr>
</table>
</div>

## Горячие клавиши

| Сочетание | Действие |
| --- | --- |
| `Alt + Shift + S` | Выделить область экрана (из любого окна) |
| `Ctrl + C` | Копировать результат в буфер обмена |
| `Ctrl + S` | Сохранить как PNG |
| `Ctrl + V` | Вставить изображение из буфера |
| `Ctrl + Z` | Отменить последнее действие (включая обрезку и ресайз) |
| `Delete` / `Backspace` | Удалить выделенную аннотацию |
| `Ctrl + ,` | Открыть настройки |
| `Scroll` | Приблизить / отдалить изображение |

## Запуск из исходников

```bash
pip install -r requirements.txt
python frame.py
```

---

<a id="english"></a>

<div align="center">

# Frame

A minimal screenshot and annotation studio for Windows.  
[Download v1.0.0](https://github.com/MrNeoner/Frame/releases/latest/download/Frame_Setup.exe) · [All Releases](https://github.com/MrNeoner/Frame/releases)

</div>

## Features

- **Instant capture** — global `Alt + Shift + S` area selection overlay, full-screen capture, or direct clipboard paste (`Ctrl + V`).
- **Clean presentation** — raw screenshot by default (zero padding/background), 8 curated gradient backdrops, and clickable sliders for padding, corner radius, and soft shadows.
- **Annotations** — smooth Bezier freehand pen, crisp vector arrows, rounded rectangles, brush & box blur for redacting sensitive data, inline text input (`Esc` to cancel), select/move/delete, eraser, and non-destructive crop.
- **Resize, rotate & upscale** — exact `W × H` pixel resize with aspect-ratio lock, `±90°` rotation, built-in offline **`2× HD`** upscaler, and lag-free zoom (`20%–400%`) with panning.
- **Six themes & typography** — Sakura, Ceramic, Warm Cream, Matcha, Espresso, and Nord Dusk; 6 bundled fonts with FreeType rendering and a theme-adaptive vector logo.
- **Bilingual UI** — instant switching between Russian and English.

## Run from Source

```bash
pip install -r requirements.txt
python frame.py
```

## License

MIT — see [LICENSE](LICENSE).
