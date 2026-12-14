# 나랏말싸미 · Naratmalssami

[한국어](#한국어) · [English](#english) · [GitHub](https://github.com/alvin0407/Naratmalssami)

## 한국어

**나랏말싸미**는 macOS에서 한컴오피스 한글로 `.hwp`·`.hwpx` 문서를 편집할 때 입력 지연과 화면 끊김을 줄이고, 문서를 안정적으로 열고 저장할 수 있도록 돕는 최적화 도구입니다.

### 개발 배경

맥북에서 연구 보고서를 쓰거나 공공기관 서식을 작성하다 보면 표와 이미지가 많은 문서를 자주 다루게 됩니다. 긴 문서를 스크롤할 때 화면이 늦게 따라오거나, 입력한 글자가 한꺼번에 나타나거나, 편집 도중 창이 잠시 멈추면 작업 흐름이 끊깁니다. macOS 업데이트 후 익숙한 설정이 달라져 다시 손봐야 할 때도 있습니다.

문서 몇 장을 수정할 때마다 가상머신을 켜거나 별도의 Windows 장비를 유지하는 수고를 줄이고 싶었습니다. 그래서 평소 쓰는 업무 문서로 성능을 측정하고, 작업이 느려지는 구간을 찾아 설정을 하나씩 조정했습니다. 그중 장기간 사용하며 안정성을 확인한 구성을 모아 훈민정음 서문의 첫 구절에서 따온 **나랏말싸미**라는 이름을 붙였습니다.

### 주요 최적화 방향

- **리소스 사용과 화면 갱신** — 장시간 편집하거나 큰 표가 있는 문서를 스크롤할 때 CPU·메모리 부담과 렌더링 지연을 줄이는 데 집중합니다.
- **macOS 호환성** — Apple Silicon 환경에서 발생하는 입력 지연, 창 표시 문제, 시스템 설정과의 충돌을 줄이는 것을 목표로 합니다.
- **설정 복원** — 시스템 전역 설정의 변경을 최소화하고, macOS 업데이트나 Mac 교체 후에도 같은 구성을 다시 적용하기 쉽게 정리했습니다.
- **문서 안정성** — 성능을 평가할 때 문서를 열고 수정하고 저장하는 전 과정에서 일관되게 동작하는지를 우선합니다.

### 지원 환경과 적용 범위

정품 macOS용 한컴오피스 한글이 설치되어 있어야 합니다. 나랏말싸미에는 한글 프로그램이 포함되지 않으며, 커널을 직접 수정하는 방식은 지양합니다.

Mac에서 한글 문서를 정기적으로 작성하거나 편집하는 분을 위한 도구입니다. 지원 여부는 Mac 모델과 칩, macOS 버전, 한글 버전의 조합에 따라 구매 전에 개별 확인합니다.

### 라이선스 및 가격

| 사용 기간 | 국내 (KRW) | 해외 (USD) |
| --- | ---: | ---: |
| 3개월 | 42,000원 | $31.99 |

macOS와 한글 업데이트에 맞춰 호환성을 계속 검증하고 유지보수하기 위해 3개월 단위로 라이선스를 제공합니다. 유효 기간 중 배포되는 호환성 패치와 안정화 업데이트는 추가 비용 없이 제공됩니다.

### 구매 및 기술 문의

구매와 기술 문의는 LinkedIn 메시지로만 받습니다. 별도의 자동 결제 페이지는 운영하지 않습니다. 아래 세 가지 정보를 보내주시면 호환성을 확인한 뒤 순차적으로 답변드립니다.

1. Mac 모델 및 칩 (예시 MacBook Pro M3)
2. 현재 macOS 버전
3. 설치된 한컴오피스 한글 버전

---

## English

**Naratmalssami** is a macOS toolkit designed to reduce input lag and rendering delays in Hancom Office Hangul while keeping everyday work with `.hwp` and `.hwpx` files reliable.

### Background

Korean government forms, contracts, and research reports often contain large tables and images. On my MacBook, scrolling through these documents could cause the screen to lag behind. Typed characters sometimes appeared in bursts, and the window occasionally froze. After some macOS updates, I also had to restore settings by hand.

I wanted to edit a few pages without starting a virtual machine or keeping a separate Windows computer. I profiled the documents I used at work, tracked down slow operations, and adjusted the configuration over time. I collected the settings that held up in daily use under the name **Naratmalssami**, drawn from the opening words of the *Hunminjeongeum* preface.

### Optimization goals

- **Resource use and rendering** — Reduce CPU and memory overhead during long editing sessions and improve scrolling in documents with complex tables.
- **macOS compatibility** — Address input latency, inconsistent window rendering, and settings conflicts on Apple Silicon Macs.
- **Reproducible setup** — Keep system-wide changes to a minimum and make it easier to restore the configuration after a macOS update or a move to a new Mac.
- **Document stability** — Prioritize reliable opening, editing, and saving when evaluating performance changes.

### Requirements and scope

You need a licensed installation of Hancom Office Hangul for macOS. Naratmalssami does not include or replace Hangul and avoids direct kernel modifications.

The toolkit is intended for people who regularly write or edit Hangul documents on a Mac. Compatibility is checked before purchase for your specific Mac model, chip, macOS version, and Hangul version.

### Licensing and pricing

| Term | South Korea (KRW) | International (USD) |
| --- | ---: | ---: |
| 3 months | ₩42,000 | $31.99 |

Three-month licenses support ongoing compatibility testing as macOS and Hangul change. All compatibility patches and maintenance updates released during your license term are included at no extra charge.

### Purchase and technical inquiries

Purchases and technical inquiries are handled exclusively through LinkedIn messages. There is no automated checkout. Please include the following details so I can check compatibility before issuing a license.

1. Mac model and chip (e.g., MacBook Pro M3)
2. Current macOS version
3. Installed version of Hancom Office Hangul

[한국어로 돌아가기](#한국어)
