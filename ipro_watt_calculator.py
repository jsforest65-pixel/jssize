import streamlit as st

# --- 1. 페이지 기본 설정 ---
st.set_page_config(
    page_title="아이프로라이팅 | 방 크기 밝기 계산기",
    page_icon="💡",
    layout="centered"
)

# --- 2. 디자인(CSS) 적용 - 다크 네이비 + 골드 톤 ---
st.markdown("""
<style>
.stApp {
    background-color: #0b0f24;
    font-family: 'Pretendard', 'Malgun Gothic', sans-serif;
}
h1, h2, h3, p, label, .stMarkdown { color: #f5f2ea !important; }
.eyebrow {
    color: #c9a24b;
    letter-spacing: 4px;
    font-size: 13px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 4px;
}
.subtext {
    color: #a8adc4;
    text-align: center;
    font-size: 15px;
    margin-bottom: 20px;
}
.result-card {
    background-color: #171e40;
    padding: 30px 24px;
    border-radius: 14px;
    border: 1px solid #2b3364;
    margin-top: 20px;
    margin-bottom: 24px;
}
.result-row {
    display: flex;
    justify-content: space-between;
    padding: 10px 0;
    border-bottom: 1px solid #2b3364;
}
.result-row:last-child { border-bottom: none; }
.result-label { color: #a8adc4; font-size: 15px; }
.result-value { color: #e8c874; font-size: 20px; font-weight: 800; }
div.stButton > button {
    background: linear-gradient(90deg, #e8c874, #c9a24b);
    color: #101431;
    font-weight: 700;
    border: none;
    border-radius: 28px;
    padding: 12px 0;
}
</style>
""", unsafe_allow_html=True)

# --- 3. 헤더 영역 ---
st.markdown('<p class="eyebrow">IPRO LIGHTING</p>', unsafe_allow_html=True)
st.markdown("<h2 style='text-align:center; margin-top:0;'>우리집 방 크기에<br>딱 맞는 밝기는?</h2>", unsafe_allow_html=True)
st.markdown('<p class="subtext">가로·세로 길이만 입력하면 평수와 추천 와트수를 바로 알려드려요</p>', unsafe_allow_html=True)

# --- 4. 사용자 입력 ---
col1, col2 = st.columns(2)
with col1:
    width_m = st.number_input("가로 (m)", min_value=0.5, max_value=20.0, value=3.0, step=0.1)
with col2:
    depth_m = st.number_input("세로 (m)", min_value=0.5, max_value=20.0, value=3.6, step=0.1)

room_type = st.selectbox("방 용도", ("일반 방 / 침실", "거실", "주방 / 다용도실", "학습 / 작업 공간"))

# --- 5. 용도별 평당 와트수 기준 (1평 = 3.3m²) ---
watt_per_pyeong = {
    "일반 방 / 침실": (11, 13),
    "거실": (13, 16),
    "주방 / 다용도실": (12, 14),
    "학습 / 작업 공간": (14, 17),
}

# --- 6. 계산 및 결과 출력 ---
if st.button("추천 밝기 계산하기", type="primary", use_container_width=True):
    area_m2 = width_m * depth_m
    pyeong = area_m2 / 3.3
    low_w, high_w = watt_per_pyeong[room_type]
    watt_low = round(pyeong * low_w / 5) * 5
    watt_high = round(pyeong * high_w / 5) * 5

    st.markdown(f"""
    <div class="result-card">
        <div class="result-row">
            <span class="result-label">면적</span>
            <span class="result-value" style="color:#f5f2ea;">{area_m2:.1f} m²</span>
        </div>
        <div class="result-row">
            <span class="result-label">평수</span>
            <span class="result-value" style="color:#f5f2ea;">{pyeong:.1f}평</span>
        </div>
        <div class="result-row">
            <span class="result-label">추천 밝기</span>
            <span class="result-value">{watt_low}~{watt_high}W</span>
        </div>
    </div>
    <p style="color:#7c83a8; font-size:13px; text-align:center; margin-top:-10px;">
        1평 = 3.3m² · 평당 {low_w}~{high_w}W 기준 (LED 칩 효율에 따라 다소 차이가 있을 수 있어요)
    </p>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader(f"📦 {watt_low}~{watt_high}W에 맞는 아이프로라이팅 제품")

    products = [
        {"name": "아이프로 비비드 20W", "range": (0, 24), "desc": "3평 이하 / 작은방"},
        {"name": "아이프로 비비드 35W", "range": (25, 44), "desc": "3~5평 / 침실, 서재"},
        {"name": "아이프로 비비드 50W", "range": (45, 64), "desc": "5~7평 / 거실, 넓은 방"},
        {"name": "아이프로 비비드 65W", "range": (65, 999), "desc": "7평 이상 / 넓은 거실"},
    ]
    matched = [p for p in products if p["range"][0] <= watt_high <= p["range"][1] or p["range"][0] <= watt_low <= p["range"][1]]
    if not matched:
        matched = [products[-1]]

    for p in matched:
        st.markdown(f"""
        <div style="background:#171e40; border:1px solid #2b3364; border-radius:10px; padding:16px 20px; margin-bottom:10px;">
            <b style="color:#f5f2ea;">{p['name']}</b><br>
            <span style="color:#a8adc4; font-size:14px;">{p['desc']}</span>
        </div>
        """, unsafe_allow_html=True)

    st.link_button("🛒 아이프로라이팅 스마트스토어 바로가기", "https://smartstore.naver.com/care-life", type="secondary", use_container_width=True)
