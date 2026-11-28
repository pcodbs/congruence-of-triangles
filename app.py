# 세 개면 충분할까? - 삼각형의 합동 조건 탐구 앱 (첫 화면)
# 성취기준 [9수03-04] 삼각형의 합동 조건을 이해하고, 이를 이용하여 두 삼각형이 합동인지 판별할 수 있다.
# 페이지: ① 세 변으로 작도 → ② 예상하고 그려 보기 → ③ 합동 판별 → ④ 내 말로 정리하기 (pages 폴더)

import streamlit as st

from common import *   # 함께 쓰는 함수 불러오기

st.set_page_config(page_title="세 개면 충분할까?", layout="wide")
준비()

# common.py가 아직 업데이트되지 않았을 때를 대비한 안전장치
if "student_id" not in st.session_state:
    st.session_state.student_id = ""
if "student_name" not in st.session_state:
    st.session_state.student_name = ""

st.title("세 개면 충분할까?")
st.write("두 삼각형이 합동인지 확인하려면 대응하는 변 3쌍, 각 3쌍을 모두 비교해야 할까요? "
         "**세 개만** 비교해도 된다면, **어떤 세 개**여야 할까요?")

# 학번과 이름을 각각 따로 입력받도록 분리
칸1, 칸2 = st.columns(2)
with 칸1:
    학번 = st.text_input("학번을 입력하세요.", value=st.session_state.student_id)
with 칸2:
    이름 = st.text_input("이름을 입력하세요.", value=st.session_state.student_name)

st.session_state.student_id = 학번
st.session_state.student_name = 이름

if 학번.strip() and 이름.strip():
    st.success(f"{학번} {이름} 학생, 왼쪽 메뉴에서 ① 페이지부터 시작하세요.")

st.divider()
st.subheader("활동 순서")
st.write("① **세 변으로 작도**: 세 변의 길이를 바꿔 가며 삼각형을 작도해 봅니다.")
st.write("② **예상하고 그려 보기**: 네 가지 조건마다 삼각형이 하나로 정해질지 먼저 예상하고, 그려서 확인합니다.")
st.write("③ **합동 판별**: 여섯 쌍의 삼각형이 합동인지 판별하고 근거를 씁니다.")
st.write("④ **내 말로 정리하기**: 친구에게 설명하듯 정리하고, 활동 기록을 내려받아 과제방에 올립니다.")

st.info("생각의 열쇠: 주어진 조건으로 삼각형이 **하나로 정해지면**, 그 조건이 같은 두 삼각형은 **합동**이다.")