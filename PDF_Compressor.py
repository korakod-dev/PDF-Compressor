import subprocess
from pathlib import Path


def compress_pdf_ghostscript(input_pdf: str, output_pdf: str):
    input_path = Path(input_pdf)
    output_path = Path(output_pdf)

    if not input_path.exists():
        raise FileNotFoundError(f"ไม่พบไฟล์: {input_pdf}")

    command = [
        "gs",
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",

        # คำสั่งพื้นฐาน
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",

        # ช่วยลดขนาดไฟล์
        "-dDetectDuplicateImages=true",
        "-dCompressFonts=true",
        "-dSubsetFonts=true",

        # แก้ปัญหา Failed to initialise downsample filter
        # โดยใช้ Bicubic แทน preset /ebook
        "-dDownsampleColorImages=true",
        "-dColorImageDownsampleType=/Bicubic",
        "-dColorImageResolution=250",

        "-dDownsampleGrayImages=true",
        "-dGrayImageDownsampleType=/Bicubic",
        "-dGrayImageResolution=250",

        "-dDownsampleMonoImages=true",
        "-dMonoImageDownsampleType=/Subsample",
        "-dMonoImageResolution=300",

        f"-sOutputFile={str(output_path)}",
        str(input_path)
    ]

    subprocess.run(command, check=True)

    original_size = input_path.stat().st_size / 1024 / 1024
    compressed_size = output_path.stat().st_size / 1024 / 1024

    print("Compress PDF ด้วย Ghostscript สำเร็จ")
    print(f"ไฟล์เดิม: {original_size:.2f} MB")
    print(f"ไฟล์ใหม่: {compressed_size:.2f} MB")
    print(f"ลดลง: {original_size - compressed_size:.2f} MB")


if __name__ == "__main__":
    compress_pdf_ghostscript(
        input_pdf="Final_กลุ่ม 4 การประเมินประสิทธิผลองค์กร และคว.pdf",
        output_pdf="ลดขนาด_Final_กลุ่ม 4 การประเมินประสิทธิผลองค์กร และคว.pdf"
    )