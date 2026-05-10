import requests

# 공공데이터포털 인증키
API_KEY = "b848dec37b093ce2db36a45941429c4ea658136bd5350d07f426dea0548c3dfd"

# 시/도 목록
sido_list = [
    "서울",
    "부산",
    "대구",
    "인천",
    "광주",
    "대전",
    "울산",
    "세종",
    "경기",
    "강원",
    "충북",
    "충남",
    "전북",
    "전남",
    "경북",
    "경남",
    "제주"
]

print("=" * 40)
print("전국 실시간 미세먼지 조회")
print("=" * 40)

# 시도 출력
for i, sido in enumerate(sido_list):

    print(f"{i+1}. {sido}")

# 사용자 입력
sido_index = int(input("\n시/도 번호 입력: ")) - 1

selected_sido = sido_list[sido_index]

print(f"\n선택한 지역: {selected_sido}")

# API 주소
url = (
    "https://apis.data.go.kr/B552584/"
    "ArpltnInforInqireSvc/"
    "getCtprvnRltmMesureDnsty"
)

# 요청 파라미터
params = {
    "serviceKey": API_KEY,
    "returnType": "json",
    "numOfRows": "100",
    "pageNo": "1",
    "sidoName": selected_sido,
    "ver": "1.0"
}

try:

    # API 요청
    response = requests.get(url, params=params)

    print("\n상태 코드:", response.status_code)

    # JSON 변환
    data = response.json()

    # 측정소 목록
    items = data["response"]["body"]["items"]

    print("\n===== 측정소 목록 =====")

    for i, item in enumerate(items):

        print(f"{i+1}. {item['stationName']}")

    # 측정소 선택
    station_index = int(input("\n측정소 번호 입력: ")) - 1

    selected_item = items[station_index]

    station_name = selected_item["stationName"]

    pm10 = selected_item["pm10Value"]

    pm25 = selected_item["pm25Value"]

    time = selected_item["dataTime"]

    # 등급 계산
    try:

        pm10_num = int(pm10)

        if pm10_num <= 30:
            grade = "좋음 😊"

        elif pm10_num <= 80:
            grade = "보통 😐"

        else:
            grade = "나쁨 😷"

    except:

        grade = "측정 불가"

    # 결과 출력
    print("\n" + "=" * 40)
    print("실시간 미세먼지 정보")
    print("=" * 40)

    print(f"시/도: {selected_sido}")

    print(f"측정소: {station_name}")

    print(f"미세먼지(PM10): {pm10}")

    print(f"초미세먼지(PM2.5): {pm25}")

    print(f"등급: {grade}")

    print(f"측정시간: {time}")

except Exception as e:

    print("\n오류 발생")

    print(e)