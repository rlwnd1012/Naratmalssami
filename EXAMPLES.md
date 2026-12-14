# 나랏말싸미 실행 예제

macOS에서 Python 3.9 이상으로 실행합니다. 별도 패키지는 필요 없습니다. 터미널에서 narat.py가 있는 폴더로 이동한 뒤 아래 파일명과 PID를 실제 값으로 바꾸세요. 문서는 외부로 전송하지 않습니다.

## 1. 문서 용량 진단

```sh
python3 narat.py inspect "보고서.hwpx"
python3 narat.py inspect "기존 문서.hwp"
```

HWPX는 내부 BinData 항목 중 압축 전 크기가 큰 순서로 최대 10개를 표시합니다. HWP는 전체 파일 크기만 확인합니다. 큰 사진이 상위에 있다면 다음 예제를 시도해 보세요.

## 2. 사진이 많은 HWPX의 공유용 사본 만들기

```sh
python3 narat.py optimize "보고서.hwpx" "보고서-공유용.hwpx" --max-edge 2400
python3 narat.py inspect "보고서-공유용.hwpx"
```

긴 변이 2400픽셀을 넘는 BinData의 JPG·JPEG만 macOS sips로 축소합니다. 더 작아진 이미지만 반영합니다. 전체 용량이 줄어들지 않으면 사본을 생성하지 않습니다. 기존 파일은 덮어쓰지 않습니다.

**JPEG 변환은 손실이 있습니다.** 스캔한 작은 글자, 도면, 사진의 방향과 색상이 달라질 수 있습니다. 원본을 보관하고 사본을 한글에서 다시 열어 페이지 수, 그림 배치와 확대 시 가독성을 확인하세요. 서명·암호·보안 문서에는 사용하지 마세요. 서명 탐지는 파일명 기반으로 제한적입니다. 신뢰하는 일반 문서만 사용하세요. 예제는 압축 해제 후 512 MiB, 10,000개 항목까지 처리합니다.

## 3. 편집 중 리소스 사용량 비교

활성 상태 보기에서 한글 프로세스의 PID를 찾으세요. 예시의 12345를 해당 값으로 바꿉니다. 각각 측정을 시작한 뒤 같은 페이지를 같은 속도로 30초간 스크롤하세요. 한글을 재시작했다면 새 PID를 확인하세요.

```sh
python3 narat.py monitor 12345 --samples 30 > before.csv
python3 narat.py monitor 12345 --samples 30 > after.csv
```

첫 측정은 원본, 두 번째는 사본으로 진행합니다. CSV에는 경과 시간, PID, ps의 CPU 사용률과 상주 메모리(MiB)가 기록됩니다. 여러 코어를 쓰면 CPU가 100%를 넘을 수 있습니다. 파일 용량 감소가 편집 속도 향상을 보장하지는 않습니다.

## 검증 범위

```sh
python3 test_narat.py
```

합성 ZIP으로 JPEG 축소, XML 유지, 원본 보존, 덮어쓰기 방지, 축소가 불필요한 경우를 검사합니다. 실제 한글 문서 호환성은 별도 확인이 필요합니다. 테스트 환경에서는 ps 실행이 제한되어 CSV 출력에 모의 값을 사용했습니다.

## English quick guide

Run the commands above on macOS with Python 3.9+. Replace the filenames and example PID. The first example lists large HWPX attachments or reports the total size of a legacy HWP file. The second creates a smaller HWPX copy using lossy JPEG resizing. Keep the original and check layout and image quality in Hangul before sharing. Use only trusted, unsigned, unencrypted files. The third records CPU usage and resident memory for one process. The automated test uses a synthetic archive and mocked process statistics. Real document compatibility and performance gains remain unverified.
