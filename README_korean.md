# Mockingbird: 지하철 비장소를 장소로 바꾸는 로봇

[English README](README.md)

**HRI 2027 Student Design Competition** (주제: *Robots in Public Spaces*) 제출작입니다.
2026-11-21 제출, 결과 발표는 2026-12-18입니다.

![Mockingbird 로봇과 축소 승강장 모형](figures/teaser_with_drawings.jpg)

## 콘셉트

지하철 승강장은 사람들이 지나가고, 기다리고, 떠나기만 하는 *비장소(non-place)*입니다.
Mockingbird는 뉴욕 브루클린 Jay St–MetroTech 역 R선 승강장을 위한 이동 로봇입니다.
기다리는 승객에게 다가가 다른 승객이 그린 그림을 보여 주고, 기다리는 동안 직접 그려 보라고 권합니다.
그림은 선로 건너편 벽의 포토 모자이크 한 칸이 되고, 승객이 직접 역을 꾸미면서 역이 *장소*가 됩니다.

디자인 목표:

- **G1 장소 만들기.** 승객이 승강장 디자인에 참여해 공간에 정체성·관계·역사를 주고, 그림을 그리지 않는 사람도 장소로 느끼게 한다.
- **G2 기다림.** 기다리는 시간이 짧든 길든 누구나 참여할 수 있고, 지루함을 덜어 준다.

## 저장소 구성

| 폴더 | 내용 |
|---|---|
| [`paper/`](paper/) | 제출한 논문 PDF (4쪽, ACM `acmart` sigconf) |
| [`figures/`](figures/) | 로봇, 축소 승강장 모형, 그림 그리기 화면 |
| [`station-selection/`](station-selection/) | 역 선정 과정: MTA GTFS 배차 분석 코드와 결과 |
| [`platform-plan/`](platform-plan/) | 직접 실측한 Jay St R 승강장 평면도: 배치 데이터와 그리는 코드 |

### 역 선정 (`station-selection/`)

기준: 배차 간격이 길 것(참여할 시간이 있어야 함) + 이용객이 많을 것.

1. `1_compute_route_headways.py`: MTA GTFS 시간표(`stops.txt`, `trips.txt`, `stop_times.txt`)로 승강장·방향·노선별 평균 배차를 시간대별로 계산 (평일 7–9시, 11–15시, 20–22시, 심야 1–5시, 토·일 11–15시).
2. `2_combine_platform_headways.py`: 한 승강장에 서는 노선을 합침.
3. `3_borough_grouping.py`: 자치구별로 묶음.

결과: 두 방향 모두 평일 낮 8분, 토요일 12분 이상인 승강장이 57개(스태튼아일랜드 철도 제외). 이 중 이용객이 가장 많은 곳이 **Jay St–MetroTech (R)** (2024년 약 825만 명).

GTFS 원본은 올리지 않았습니다. MTA에서 받으세요: <https://rrgtfsfeeds.s3.amazonaws.com/gtfs_subway.zip> (feed 버전 `20261028-fall-2026-pick`, 2026-11-01 ~ 2027-05-15 시행). 코드 옆 `x/` 폴더에 압축을 풀면 됩니다.
자료 출처는 [`DATA_SOURCES_korean.md`](station-selection/DATA_SOURCES_korean.md), 후보 역 비교는 [`station_selection_korean.md`](station-selection/station_selection_korean.md)에 있습니다.

### 승강장 평면도 (`platform-plan/`)

현장에서 바닥 보도블럭을 단위로 실측하고(1칸 = 블럭 4장 = 1,120mm) 손으로 스케치했습니다.
`platform_data.py`에 실측 배치(기둥, 계단, 에스컬레이터, 벤치, 쓰레기통, 점자 블록)가 있고, `draw_platform.py`가 SVG/PNG로 그립니다:

```
python platform-plan/draw_platform.py 출력_이름
```

초록 구역은 로봇이 다닐 수 있는 곳이고, 주황 별은 가장 넓은 구역(80.64m × 2.24m)으로 로봇 안전 구역입니다.

| 1부 | 2부 |
|---|---|
| ![1부](platform-plan/jay_st_r_platform_final_part1.png) | ![2부](platform-plan/jay_st_r_platform_final_part2.png) |

## 팀과 역할

서로 다른 세 학교의 학부생 3명이 지도교수·연구실 지원 없이 진행했습니다.

- **이태헌** (고려대학교 건축사회환경공학부 + 전기전자공학부 이중전공, NYU 교환학생): 콘셉트와 두 번의 큰 방향 전환, 논문 전체 작성, 역 선정 기준과 데이터 출처 결정, 승강장 현장 실측, 모의 시연 의견을 바람(W1–W7)과 로봇 조건(N1–N14)으로 정리, 디자인 목표와 평가 방법, 시연 계획, LaTeX 최종 조립과 제출.
- **김보성** (서울대학교), **권지민** (경북대학교): 로봇 데모 하드웨어·소프트웨어(Arduino UNO R4 WiFi, 휴대폰을 화면 겸 메인 컨트롤러로 사용, 축소 모형에서 사람 감지)와 시연 영상.
  <!-- TODO: 팀원에게 확인한 뒤 누가 어느 부분을 했는지 적기. -->

## 생성형 AI 사용

논문에 밝힌 대로, GTFS 배차 계산 코드 작성, 손 스케치와 실측값을 바탕으로 한 평면도 그리기, 그림 정리에 생성형 AI를 썼습니다. 기준, 데이터 출처, 실측값, 평면도 수정 사항은 모두 팀이 정했습니다. 글의 번역과 다듬기에도 AI를 썼습니다.

## 할 일

- [ ] 시연 영상 링크 넣기.
- [ ] 로봇·그림 UI 코드는 **만든 팀원이 동의한 뒤에만** 올리기.
- [ ] `figures/mock_demo_drawings_grid.png`(모의 시연 그림 12장): 논문 게재 동의는 받음. 저장소를 공개하기 전에 GitHub 공개까지 포함되는지 확인하기.
- [ ] 최종본(2027-01-02) 이후 ACM 권리 양식을 확인하고 PDF 바꾸기.

## 인용

```
Taeheon Lee, Bosung Kim, and Jimin Bella Kwon. 2027. Mockingbird: A Robot Turning Subway Non-Places into Places.
HRI 2027 Student Design Competition (submitted).
```
