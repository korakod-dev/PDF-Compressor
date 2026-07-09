# PDF Compressor

บีบอัดขนาดไฟล์ PDF ให้เล็กลง มีให้ใช้ 2 แบบ:

1. **เว็บแอป** ([index.html](index.html)) — ทำงานฝั่ง browser ล้วน ๆ ด้วย [pdf.js](https://github.com/mozilla/pdf.js) และ [pdf-lib](https://github.com/Hopding/pdf-lib) ไม่ต้องอัปโหลดไฟล์ขึ้นเซิร์ฟเวอร์
2. **สคริปต์ Python** ([PDF_Compressor.py](PDF_Compressor.py)) — ใช้ [Ghostscript](https://www.ghostscript.com/) บีบอัดไฟล์ผ่าน command line

## วิธีใช้งานเว็บแอป

เปิดไฟล์ [index.html](index.html) ในเบราว์เซอร์ (หรือรันเว็บเซิร์ฟเวอร์ในเครื่องแล้วเปิดผ่าน `http://localhost`) จากนั้นลากไฟล์ PDF ไปวางเพื่อบีบอัด

ดูวิธีใช้แบบละเอียดได้ที่ [manual.html](manual.html)

## วิธีใช้งานสคริปต์ Python

ต้องติดตั้ง [Ghostscript](https://www.ghostscript.com/) (คำสั่ง `gs`) ไว้ในเครื่องก่อน

```bash
python3 PDF_Compressor.py
```

แก้ไขชื่อไฟล์ `input_pdf` / `output_pdf` ในไฟล์ [PDF_Compressor.py](PDF_Compressor.py) ตามต้องการ

## โครงสร้างโปรเจกต์

```
.
├── index.html          # เว็บแอปบีบอัด PDF
├── manual.html          # คู่มือการใช้งาน
├── PDF_Compressor.py    # สคริปต์บีบอัดด้วย Ghostscript
└── TestFile/            # ไฟล์ตัวอย่างสำหรับทดสอบ
```
