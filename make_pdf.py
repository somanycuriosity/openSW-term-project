
import argparse
import os
from PIL import Image

IMAGE_EXTS = (".jpg", ".jpeg", ".png")


def main():
    parser = argparse.ArgumentParser(
        description="스캔 결과 이미지를 PDF 한 파일로 묶기"
    )
    parser.add_argument(
        "--folder", default="output",
        help="스캔 결과 이미지 폴더"
    )
    parser.add_argument(
        "--out", default="scanned.pdf",
        help="만들 PDF 파일 이름"
    )
    args = parser.parse_args()

    if not os.path.isdir(args.folder):
        print("폴더를 찾을 수 없습니다:", args.folder)
        return

    files = sorted(
        f for f in os.listdir(args.folder)
        if f.lower().endswith(IMAGE_EXTS)
    )

    if not files:
        print("PDF로 만들 이미지가 없습니다. 먼저 스캔을 실행하세요.")
        return

    pages = [
        Image.open(os.path.join(args.folder, f)).convert("RGB")
        for f in files
    ]

    pages[0].save(
        args.out,
        save_all=True,
        append_images=pages[1:]
    )

    print(f"PDF 저장 완료: {args.out} (총 {len(pages)}쪽)")


if __name__ == "__main__":
    main()
