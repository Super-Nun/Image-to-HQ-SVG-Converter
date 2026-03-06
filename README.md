# Image to High-Quality SVG Converter 🖼️➡️🎨

*Read this in: [English](#english) | [ภาษาไทย](#ภาษาไทย)*

---

<a name="english"></a>
## 🌐 English Version

This tool converts raster images (PNG, JPG) into high-quality SVG files suitable for web use, using `vtracer` to maintain detail and color.

### 🛠️ Installation
1. Ensure **Python** is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 🚀 Usage
**Basic Conversion:**
```bash
python image_to_svg.py profile.png
```
*Generates `profile.svg` in the same directory.*

**High Detail / Color (Recommended for web graphics):**
```bash
python image_to_svg.py profile.png --preset photo
```

**Flat Logos / Graphics:**
```bash
python image_to_svg.py logo.png --preset logo
```

**Black & White:**
```bash
python image_to_svg.py profile.png --binary
```

---

<a name="ภาษาไทย"></a>
## 🇹🇭 ภาษาไทย (Thai Version)

เครื่องมือสำหรับแปลงไฟล์ภาพ (PNG, JPG) เป็นไฟล์ SVG คุณภาพสูงที่เหมาะสำหรับใช้ในเว็บไซต์ โดยใช้ `vtracer` เพื่อรักษาความละเอียดและสีสันให้เหมือนต้นฉบับมากที่สุด

### 🛠️ วิธีการติดตั้ง
1. ตรวจสอบว่ามี **Python** ติดตั้งอยู่ในเครื่อง
2. ติดตั้ง Library ที่จำเป็น:
   ```bash
   pip install -r requirements.txt
   ```

### 🚀 วิธีการใช้งาน
**การแปลงไฟล์พื้นฐาน:**
```bash
python image_to_svg.py profile.png
```
*จะได้ไฟล์ `profile.svg` ในโฟลเดอร์เดียวกัน*

**โหมดคุณภาพสูง/สีเหมือนจริง (แนะนำสำหรับกราฟิกเว็บ):**
```bash
python image_to_svg.py profile.png --preset photo
```

**โหมดโลโก้ (เส้นคมชัด ไฟล์ขนาดเล็ก):**
```bash
python image_to_svg.py logo.png --preset logo
```

**โหมดขาวดำ:**
```bash
python image_to_svg.py profile.png --binary
```

---

## ⚙️ Options / ตัวเลือกเพิ่มเติม

| Option | Description (EN) | คำอธิบาย (TH) |
| :--- | :--- | :--- |
| `input` | Source image path | พาธของไฟล์ภาพต้นฉบับ |
| `-o`, `--output` | Output SVG filename | ระบุชื่อไฟล์ SVG ขาออก |
| `-p`, `--preset` | Quality: `photo`, `logo`, `default` | เลือกคุณภาพภาพ |
| `-b`, `--binary` | Black & White mode | โหมดขาวดำ |
| `-m`, `--mode` | `spline` (curvy), `polygon` (sharp) | รูปแบบเส้น (โค้ง/เหลี่ยม) |
