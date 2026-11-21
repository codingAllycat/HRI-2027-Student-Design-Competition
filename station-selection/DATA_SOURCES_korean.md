# 역 선정에 쓴 데이터 (2026-11-20)

## 1. 배차 간격: MTA 공식 시간표 데이터 (GTFS)
- 파일: mta_gtfs_subway_fall2026.zip (원본: https://rrgtfsfeeds.s3.amazonaws.com/gtfs_subway.zip, MTA 개발자 자료)
- feed_info.txt: MTA New York City Transit, 시행 2026-11-01 ~ 2027-05-15, 버전 20261028-fall-2026-pick
- 쓰는 파일: stop_times.txt (열차별 역 출발 시각), trips.txt (노선, 평일/토/일 구분), stops.txt (역 이름, 좌표)
- 계산: 시간대 길이 ÷ 그 시간대에 그 승강장·방향을 출발하는 열차 수 = 평균 배차(분). 양방향 평균.
- 스크립트: 1_compute_route_headways.py → 2_combine_platform_headways.py → 3_borough_grouping.py
- 결과: station_headways_gtfs_fall2026.csv, station_headways_with_borough.csv (열 b = 자치구, 좌표로 대략 나눔)
- 직접 확인용: check_JaySt_R_weekday_11to15.txt (Jay St R 승강장의 실제 출발 시각 목록)
- 엑셀에서 확인하는 법: zip을 풀고 stop_times.txt를 열어 stop_id가 R29N 또는 R29S인 행을 거르면 Jay St R 승강장 시각이 나와요. trip_id 안에 Weekday/Saturday/Sunday가 들어 있어요.

## 2. 역 이용객: 각 역 Wikipedia 정보상자 (MTA 연간 집계 인용, 2차 자료)
- Jay St–MetroTech: https://en.wikipedia.org/wiki/Jay_Street%E2%80%93MetroTech_station (2024, 8,252,709, 25위)
- 57 St (F/M): https://en.wikipedia.org/wiki/57th_Street_station_(IND_Sixth_Avenue_Line) (2024, 3,816,096, 109위)
- 4 Av–9 St: https://en.wikipedia.org/wiki/Fourth_Avenue/Ninth_Street_station (2025, 3,120,872, 120위)
- 21 St–Queensbridge: https://en.wikipedia.org/wiki/21st_Street%E2%80%93Queensbridge_station (2025, 2,815,320, 135위)
- 86 St (R): https://en.wikipedia.org/wiki/86th_Street_station_(BMT_Fourth_Avenue_Line) (2025, 2,738,880, 140위)
- 원본 확인: MTA 2025 이용객 페이지의 엑셀 https://www.mta.info/agency/new-york-city-transit/ridership/2025 (제 환경에서는 열리지 않았음)
- Court St–Borough Hall은 확인 못 함

## 3. 자치구별 만족도
- MTA Customers Count Fall 2025, 태헌 님이 올린 그림 (브롱크스 52%, 브루클린 63%, 맨해튼 65%, 퀸스 59%, 스태튼아일랜드 79%)

## 4. 지하철 전체 하루 이용객
- 태헌 님이 올린 MTA_Daily_Ridership_Data__2020_-_2025 CSV (2020-03-01 ~ 2025-01-09, 지하철 전체 합계, 역별 아님)
