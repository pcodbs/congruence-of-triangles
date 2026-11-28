# ④ 내 말로 정리하고 활동 기록 내려받기
import math

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from common import *   # 함께 쓰는 계산·그리기 함수 불러오기

st.set_page_config(page_title="④ 내 말로 정리하기", layout="wide")
준비()

st.header("내 말로 정리하기")
조건전체 = ["세 변", "두 변과 그 끼인각", "두 변과 끼인각이 아닌 한 각", "한 변과 그 양 끝 각", "세 각"]
합동조건 = ["세 변", "두 변과 그 끼인각", "한 변과 그 양 끝 각"]

# ② 페이지 조건별 실제 결과 (예상 요약 계산용)
실제_조건별 = {
    "두 변과 그 끼인각": "항상 하나로 정해진다",
    "두 변과 끼인각이 아닌 한 각": "하나로 정해지지 않을 수 있다",
    "한 변과 그 양 끝 각": "항상 하나로 정해진다",
    "세 각": "하나로 정해지지 않을 수 있다",
}

with st.form("정리"):
    고른것 = st.multiselect("대응하는 것이 각각 같을 때 두 삼각형이 합동이 되는 조건을 모두 고르세요.", 조건전체)
    
    st.markdown("""
    **친구가 "두 변의 길이와 한 각의 크기만 같으면 두 삼각형은 무조건 합동이야!"라고 말했어요.**  
    (1) 친구의 말이 맞는지 틀린지 먼저 판단해 보세요.  
    (2) 그렇게 생각한 이유를 **② 페이지에서 본 그림의 특징**(원의 교점 등)을 근거로 들어 설명해 보세요.
    """)
    문장 = st.text_area("친구에게 보낼 설명을 적어 보세요.", height=120)
    제출 = st.form_submit_button("제출하기")

if 제출:
    if not 문장.strip():
        st.warning("친구에게 보낼 설명을 먼저 작성해 주세요.")
    else:
        빠진것 = [x for x in 합동조건 if x not in 고른것]
        더한것 = [x for x in 고른것 if x not in 합동조건]
        if not 빠진것 and not 더한것:
            st.success("세 가지 합동 조건을 모두 바르게 골랐어요.")
            결과 = "정답"
        else:
            결과 = "다시"
            if 빠진것:
                st.warning("빠진 조건이 있어요: " + ", ".join(빠진것))
            if 더한것:
                st.warning("합동 조건이 아닌 것을 골랐어요: " + ", ".join(더한것) + " → ② 페이지에서 다시 그려 보세요.")
        기록하기("④ 정리", ", ".join(고른것), 문장, 결과)

        with st.expander("선생님의 예시 답 보기"):
            st.write("친구의 말은 틀렸어. 두 변의 길이와 한 각의 크기가 같더라도 그 각이 **두 변 사이의 끼인각**일 때만 항상 삼각형이 하나로 정해져서 합동이 돼. "
                     "② 페이지 그림에서 보았듯이 끼인각이 아니면 점 A를 중심으로 그린 원이 반직선 BC와 두 점에서 만나 모양이 다른 두 삼각형이 만들어질 수 있거든.")

st.divider()
st.subheader("나의 활동 기록")

맞은예상수 = sum(1 for k, v in 실제_조건별.items() if st.session_state.predictions.get(k) == v)
완료예상수 = sum(1 for k in 실제_조건별 if k in st.session_state.predictions)
st.metric("② 네 가지 조건 중 예상이 맞은 것", f"{맞은예상수}개 (총 {완료예상수}/4개 참여)")

if st.session_state.records:
    기록표 = pd.DataFrame(st.session_state.records)
    st.dataframe(기록표)
    
    # [수정] 학번 또는 이름 미입력 시 경고 안내 추가 및 파일명에 학번_이름 반영
    학번 = st.session_state.student_id.strip()
    이름 = st.session_state.student_name.strip()
    if not 학번 or not 이름:
        st.warning("왼쪽 사이드바의 'app' 첫 화면으로 돌아가 학번과 이름을 모두 입력해야 파일 이름에 기록됩니다.")
    파일표시 = f"{학번}_{이름}" if (학번 and 이름) else (학번 or 이름 or "기록")
        
    st.download_button("기록 내려받기 (CSV)", 기록표.to_csv(index=False).encode("utf-8-sig"),
                       file_name=f"합동조건_{파일표시}.csv", mime="text/csv")
    st.caption("내려받은 파일을 과제방에 올려 주세요. 선생님이 예상과 이유를 읽고 다음 시간에 이야기 나눌 거예요.")
else:
    st.write("아직 제출한 기록이 없어요. ①~④ 페이지에서 제출하면 여기에 쌓여요.")