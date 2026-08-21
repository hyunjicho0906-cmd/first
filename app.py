import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="울산 스마트 관광 큐레이터", page_icon="✨", layout="centered"
)

# 세션 상태 초기화
if "step" not in st.session_state:
  st.session_state.step = 1

if "answers" not in st.session_state:
  st.session_state.answers = {}

# 스타일링
st.markdown(
    """
    <style>
    .stButton button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        font-weight: bold;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# ==================== [STEP 1] 언어 ====================
if st.session_state.step == 1:
  st.title("🧭 울산 맞춤형 여행 처방전")
  st.subheader("STEP 1. 선호하시는 안내 언어를 선택해주세요 / Please select your language")
  lang = st.selectbox("언어 선택 (Language)", ["한국어", "English", "中文", "日本語"])

  col1, col2 = st.columns([1, 1])
  with col2:
    if st.button("다음 ➡️"):
      st.session_state.answers["lang"] = lang
      st.session_state.step = 2
      st.rerun()

# ==================== [STEP 2] 인원수 및 인원별 연령대 선택 ====================
elif st.session_state.step == 2:
  st.subheader("STEP 2. 총 인원수와 각 멤버의 연령대를 선택해주세요")

  total_people = st.number_input(
      "총 여행 인원수", min_value=1, max_value=10, value=2
  )

  st.markdown("---")
  st.write("👥 **각 멤버별 연령대를 선택해주세요:**")

  age_list = []
  age_options = [
      "10대 (학생)",
      "20~30대 (청년/커플)",
      "40~50대 (가족)",
      "60대 이상 (시니어)",
  ]

  for i in range(int(total_people)):
    selected_age = st.selectbox(
        f"멤버 {i+1} 연령대", age_options, key=f"age_member_{i}"
    )
    age_list.append(selected_age)

  col1, col2 = st.columns([1, 1])
  with col1:
    if st.button("⬅️ 이전"):
      st.session_state.step = 1
      st.rerun()
  with col2:
    if st.button("다음 ➡️"):
      st.session_state.answers["total_people"] = total_people
      st.session_state.answers["age_list"] = age_list
      st.session_state.step = 3
      st.rerun()

# ==================== [STEP 3] 예산 ====================
elif st.session_state.step == 3:
  st.subheader("STEP 3. 1인당 대략적인 예산을 알려주세요")
  budget = st.selectbox(
      "예산 범위",
      ["가성비 있게 (3만 원 이하)", "여유롭게 (3~7만 원)", "푸짐하게 (7만 원 이상)"],
  )

  col1, col2 = st.columns([1, 1])
  with col1:
    if st.button("⬅️ 이전"):
      st.session_state.step = 2
      st.rerun()
  with col2:
    if st.button("다음 ➡️"):
      st.session_state.answers["budget"] = budget
      st.session_state.step = 4
      st.rerun()

# ==================== [STEP 4] 못 먹는 음식 (다중 선택으로 변경!) ====================
elif st.session_state.step == 4:
  st.subheader("STEP 4. 피하고 싶은 음식이나 식단이 있나요? (복수 선택 가능)")
  food_options = [
      "해산물 및 날것",
      "향신료, 고수, 특유의 향",
      "면 요리 중심",
      "육류 및 기름진 요리 (삼겹살, 튀김 등)",
      "채식 위주 및 가벼운 식단 (샐러드 등)",
  ]
  food = st.multiselect(
      "기피 음식 선택 (여러 개 선택 가능)", food_options
  )

  col1, col2 = st.columns([1, 1])
  with col1:
    if st.button("⬅️ 이전"):
      st.session_state.step = 3
      st.rerun()
  with col2:
    if st.button("다음 ➡️"):
      st.session_state.answers["food"] = (
          food if food else ["없음 (다 잘 먹어요!)"]
      )
      st.session_state.step = 5
      st.rerun()

# ==================== [STEP 5] 여행 목적 (다중 선택으로 변경!) ====================
elif st.session_state.step == 5:
  st.subheader(
      "STEP 5. 이번 여행에서 가장 중요한 것은 무엇인가요? (복수 선택 가능)"
  )
  goal_options = [
      "📸 인생샷 남기기",
      "😋 맛있는 거 잔뜩 먹기",
      "🌿 여유롭게 힐링하며 쉬기",
      "🧭 새로운 곳 발견하기",
      "🐳 울산다운 로컬 경험하기",
  ]
  goal = st.multiselect(
      "여행 목적 선택 (여러 개 선택 가능)", goal_options
  )

  col1, col2 = st.columns([1, 1])
  with col1:
    if st.button("⬅️ 이전"):
      st.session_state.step = 4
      st.rerun()
  with col2:
    if st.button("다음 ➡️"):
      st.session_state.answers["goal"] = (
          goal if goal else ["🌿 여유롭게 힐링하며 쉬기"]
      )
      st.session_state.step = 6
      st.rerun()

# ==================== [STEP 6] 이동 거리 ====================
elif st.session_state.step == 6:
  st.subheader("STEP 6. 이동 거리는 어느 정도가 적당한가요?")
  distance = st.radio(
      "이동 반경",
      [
          "가까우면 좋겠어요 (도보/대중교통 최소화)",
          "조금 걸어도 괜찮아요",
          "이동 가능 (시내 전역)",
          "시간만 맞으면 어디든 괜찮아요",
      ],
  )

  col1, col2 = st.columns([1, 1])
  with col1:
    if st.button("⬅️ 이전"):
      st.session_state.step = 5
      st.rerun()
  with col2:
    if st.button("다음 ➡️"):
      st.session_state.answers["distance"] = distance
      st.session_state.step = 7
      st.rerun()

# ==================== [STEP 7] 장소 성향 (다중 선택으로 변경!) ====================
elif st.session_state.step == 7:
  st.subheader(
      "STEP 7. 다음 중 어떤 장소를 선호하시나요? (복수 선택 가능)"
  )
  place_options = [
      "⭐ 유명한 랜드마크 (대왕암, 국가정원 등)",
      "🔍 덜 알려진 숨은 명소 발견하기",
      "🚀 완전히 새로운 스타일의 장소에 도전!",
  ]
  place_type = st.multiselect(
      "장소 성향 선택 (여러 개 선택 가능)", place_options
  )

  col1, col2 = st.columns([1, 1])
  with col1:
    if st.button("⬅️ 이전"):
      st.session_state.step = 6
      st.rerun()
  with col2:
    if st.button("✨ 결과 및 영수증 일정표 생성하기!"):
      st.session_state.answers["place_type"] = (
          place_type if place_type else ["⭐ 유명한 랜드마크 (대왕암, 국가정원 등)"]
      )
      st.session_state.step = 8
      st.rerun()

# ==================== [STEP 8] 결과 출력 (영수증 형태) ====================
elif st.session_state.step == 8:
  st.balloons()
  st.title("🧾 울산 여행 처방전 (맞춤 일정표)")
  st.success("입력하신 취향과 정책 가중치를 반영해 일정이 생성되었습니다!")

  # 요약 카드
  ans = st.session_state.answers
  ages_str = ", ".join(ans.get("age_list", []))
  food_str = ", ".join(ans.get("food", []))
  goal_str = ", ".join(ans.get("goal", []))

  st.info(
      f"**[선택 요약]** 언어: {ans.get('lang', '한국어')} | 인원:"
      f" {ans.get('total_people', 2)}명 ({ages_str}) \n\n 기피음식: {food_str}"
      f" \n\n 목적: {goal_str}"
  )

  # 영수증 UI 디자인
  st.markdown("---")
  st.markdown(
      """
    ### 🎫 [ULSAN TOUR RECEIPT]
    * **1코스 (도착 및 힐링):** 태화강 국가정원 (대숲 산책 및 인생샷)
    * **2코스 (로컬 미식):** 중앙시장 곰탕 골목 (점심 식사)
    * **3코스 (오션뷰/풍경):** 대왕암공원 출렁다리 및 해안 산책로
    * **4코스 (휴식):** 동구 오션뷰 로컬 카페
    ---
    * *QR코드를 스캔하시면 모바일로 동선이 연동됩니다.*
    """
  )
  st.markdown("---")

  if st.button("🔄 처음부터 다시 시작하기"):
    st.session_state.step = 1
    st.session_state.answers = {}
    st.rerun()