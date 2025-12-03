"""
Streamlit ML & API 통합 앱 (멀티페이지)

실행 전:
1. python train_model.py 실행하여 모델 저장
2. .streamlit/secrets.toml에 GEMINI_API_KEY 설정

실행: streamlit run main.py
"""

import streamlit as st

# =============================================================================
# 앱 전체 설정
# =============================================================================
st.set_page_config(
    page_title="ML & AI 통합 앱",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================================
# 페이지 정의 (st.Page)
# =============================================================================
home_page = st.Page(
    page="pages/home.py",
    title="홈",
    icon="🏠",
    default=True
)

ml_page = st.Page(
    page="pages/ml_prediction.py",
    title="붓꽃 품종 예측",
    icon="🌸"
)

chat_page = st.Page(
    page="pages/gemini_chat.py",
    title="Gemini 챗봇",
    icon="💬"
)

db_page = st.Page(
    page="pages/db_analysis.py",
    title="음악 DB 분석",
    icon="🎵"
)

# =============================================================================
# 네비게이션 구성 (st.navigation)
# =============================================================================
pg = st.navigation({
    "메인": [home_page],
    "기능": [ml_page, chat_page, db_page]
})

# =============================================================================
# 공통 사이드바
# =============================================================================
with st.sidebar:
    st.caption("© 2025 ML & AI 통합 앱")

# =============================================================================
# 페이지 실행
# =============================================================================
pg.run()
