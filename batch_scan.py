import argparse
import os
import cv2
from scan import find_document, enhance
from transform import four_point_transform

IMAGE_EXTS = (".jpg", ".jpeg", ".png")


def scan_image(path, mode):
    """사진 한 장을 스캔해서 결과 이미지를 돌려줌 (실패하면 None)"""
    original = cv2.imread(path)
    if original is None:
        return None

    ratio = original.shape[0] / 500.0
    small = cv2.resize(original, (int(original.shape[1] / ratio), 500))

    pts, _ = find_document(small)
    if pts is None:
        return None

    warped = four_point_transform(original, pts * ratio)
    return enhance(warped, mode)


def main():
    parser = argparse.ArgumentParser(description="폴더 안의 사진을 한 번에 스캔")
    parser.add_argument("--folder", required=True, help="사진이 들어 있는 폴더")
    parser.add_argument(
        "--mode", default="bw", choices=["color", "gray", "bw"], help="결과 스타일"
    )
    parser.add_argument("--out", default="output", help="결과를 저장할 폴더")
    args = parser.parse_args()

    if not os.path.isdir(args.folder):
        print("폴더를 찾을 수 없습니다:", args.folder)
        return

    files = sorted(
        f for f in os.listdir(args.folder) if f.lower().endswith(IMAGE_EXTS)
    )
    if not files:
        print("폴더에 사진(jpg, jpeg, png)이 없습니다.")
        return

    os.makedirs(args.out, exist_ok=True)
    success, fail = 0, 0

    for f in files:
        result = scan_image(os.path.join(args.folder, f), args.mode)
        if result is None:
            print(f"[실패] {f}")
            fail += 1
            continue

        name = os.path.splitext(f)[0]
        out_path = os.path.join(args.out, f"{name}_scan.jpg")
        cv2.imwrite(out_path, result)
        print(f"[완료] {f} -> {out_path}")
        success += 1

    print(f"\n총 {len(files)}장 중 성공 {success}장, 실패 {fail}장")


if __name__ == "__main__":
    main()