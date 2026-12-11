import argparse
import os
import cv2
from transform import four_point_transform


def show(title, img, height=600):
    """큰 이미지를 화면에 맞게 줄여서 보여주기"""
    ratio = height / img.shape[0]
    cv2.imshow(title, cv2.resize(img, (int(img.shape[1] * ratio), height)))


def find_document(image):
    """이미지에서 가장 큰 사각형(종이)의 꼭짓점 4개 찾기"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edged = cv2.Canny(blur, 75, 200)

    contours, _ = cv2.findContours(edged, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:5]

    for c in contours:
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)
        if len(approx) == 4:          # 꼭짓점이 4개면 종이로 판단
            return approx.reshape(4, 2), edged
    return None, edged


def enhance(image, mode):
    """결과 이미지 보정: color(원본색), gray(흑백), bw(스캔 느낌)"""
    if mode == "color":
        return image
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    if mode == "gray":
        return gray
    return cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                 cv2.THRESH_BINARY, 21, 10)


def main():
    parser = argparse.ArgumentParser(description="OpenCV 문서 스캐너")
    parser.add_argument("--image", required=True, help="스캔할 사진 경로")
    parser.add_argument("--mode", default="bw", choices=["color", "gray", "bw"],
                        help="결과 스타일")
    parser.add_argument("--show", action="store_true", help="처리 과정 화면에 표시")
    args = parser.parse_args()

    original = cv2.imread(args.image)
    if original is None:
        print("이미지를 찾을 수 없습니다:", args.image)
        return

    # 빠른 처리를 위해 높이 500으로 줄여서 종이 찾기
    ratio = original.shape[0] / 500.0
    small = cv2.resize(original, (int(original.shape[1] / ratio), 500))

    pts, edged = find_document(small)
    if pts is None:
        print("문서를 찾지 못했습니다. 어두운 배경에 종이 전체가 보이게 찍어보세요.")
        return

    # 원래 크기 좌표로 되돌려서 변환
    warped = four_point_transform(original, pts * ratio)
    result = enhance(warped, args.mode)

    os.makedirs("output", exist_ok=True)
    name = os.path.splitext(os.path.basename(args.image))[0]
    out_path = os.path.join("output", f"{name}_scan.jpg")
    cv2.imwrite(out_path, result)
    print("저장 완료:", out_path)

    if args.show:
        outline = small.copy()
        cv2.drawContours(outline, [pts], -1, (0, 255, 0), 2)
        show("1. Edges", edged)
        show("2. Document Outline", outline)
        show("3. Scanned", result)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()