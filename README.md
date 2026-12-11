# openSW-term-project
Open Source SW Term project
# 📄 OpenCV Document Scanner

## 프로젝트 개요
휴대폰으로 비스듬히 찍은 문서 사진에서 종이 영역을 자동으로 찾아,
정면에서 본 것처럼 반듯하게 펴고 스캐너로 스캔한 것처럼 깔끔하게 보정해주는 프로그램입니다.
여러 장의 사진을 한 번에 처리하고, 결과를 PDF 파일 하나로 묶어 저장할 수도 있습니다.

## 데모
| 원본 사진 | 스캔 결과 |
|:---:|:---:|
| ![before](images/demo_before.jpg) | ![after](images/demo_after.jpg) |

## 처리 과정
1. **엣지 검출**: 사진을 흑백으로 바꾸고 Canny 알고리즘으로 윤곽선을 찾습니다.
2. **문서 탐지**: 윤곽선 중 가장 큰 사각형을 종이로 판단하고 꼭짓점 4개를 구합니다.
3. **원근 변환**: 꼭짓점 4개를 이용해 기울어진 종이를 정면에서 본 모양으로 폅니다.
4. **스캔 효과**: 적응형 이진화로 그림자를 줄이고 글씨를 선명하게 만듭니다.

## 사용 패키지와 버전
| 패키지 | 버전 |
|---|---|
| Python | [3.13.x] |
| opencv-python | [4.x.x] |
| numpy | [2.x.x] |
| Pillow | [11.x.x] |

## 설치 방법
```bash
git clone https://github.com/somanycuriosity/openSW-term-project.git
cd openSW-term-project
python -m venv venv
venv\Scripts\activate        # Mac: source venv/bin/activate
pip install -r requirements.txt
```

## 실행 방법
```bash
# 사진 한 장 스캔 (--show: 처리 과정을 창으로 보기)
python scan.py --image images/sample.jpg --show

# 결과 스타일 선택 (color: 원본색 / gray: 흑백 / bw: 스캔 느낌, 기본값)
python scan.py --image images/sample.jpg --mode color

# 폴더 안의 사진을 한 번에 스캔
python batch_scan.py --folder images

# 스캔 결과(output 폴더)를 PDF 하나로 묶기
python make_pdf.py
```
결과 이미지는 `output` 폴더에, PDF는 `scanned.pdf`로 저장됩니다.

> 💡 **촬영 팁**: 종이와 배경의 색 차이가 클수록 잘 인식됩니다. 종이의 네 모서리가 모두 사진에 나오게 찍어주세요.

## 파일 구성
```
├── scan.py           # 문서 인식과 스캔 (메인)
├── transform.py      # 원근 변환 모듈
├── batch_scan.py     # 폴더 일괄 스캔
├── make_pdf.py       # PDF 저장
├── requirements.txt  # 필요한 패키지 목록
└── images/           # 샘플 및 데모 이미지
```

## 팀원 및 역할
| 이름 | GitHub | 역할 |

| 김범진(팀장) | somanycuriosity | 기본 스캔 기능, 원근 변환 모듈, README, PR 관리 |
| 김우주 | kim-woo-joo | PDF 저장 기능 (make_pdf.py) |
| 최재웅 | jwmimi0119 | 폴더 일괄 스캔 기능 (batch_scan.py) |

## 참고 자료
- OpenCV 공식 문서: https://docs.opencv.org
- PyImageSearch, "How to Build a Kick-Ass Mobile Document Scanner in Just 5 Minutes"
- Pillow 공식 문서: https://pillow.readthedocs.io
- 테스트 이미지: 팀에서 직접 촬영