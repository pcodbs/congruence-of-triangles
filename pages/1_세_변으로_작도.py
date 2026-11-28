# ① 세 변의 길이가 주어지면 삼각형이 하나로 정해질까?
import math

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from common import *   # 함께 쓰는 계산·그리기 함수 불러오기

st.set_page_config(page_title="① 세 변으로 작도", layout="wide")
준비()

st.header("세 변의 길이를 알면 삼각형이 하나로 정해질까?")

예상보기_1 = ["항상 하나로 정해진다", "하나로 정해지지 않을 수 있다"]
실제_1 = "항상 하나로 정해진다"

# [수정] ② 페이지와 일관된 학습 흐름(예상 → 확인)을 위해 작도 전 먼저 예상하기 단계 추가
if "세 변" not in st.session_state.predictions:
    with st.form("예상_세변"):
        예상 = st.radio("'세 변의 길이'가 주어졌을 때, 이 조건으로 삼각형을 그리면", 예상보기_1, index=None)
        이유 = st.text_input("그렇게 예상한 이유를 한 문장으로 써 보세요.")
        제출 = st.form_submit_button("예상 제출하고 작도해 보기")
    if 제출:
        if 예상 is None:
            st.warning("예상을 먼저 골라 주세요.")
        elif not 이유.strip():
            st.warning("예상한 이유를 한 문장이라도 써 주세요.")
        else:
            st.session_state.predictions["세 변"] = 예상
            기록하기("① 예상: 세 변", 예상, 이유, "맞음" if 예상 == 실제_1 else "다름")
            st.rerun()

# 예상을 제출한 뒤에만 작도 슬라이더와 그림이 열린다
if "세 변" in st.session_state.predictions:
    내예상 = st.session_state.predictions["세 변"]
    st.write(f"내 예상: **{내예상}**")

    왼쪽, 오른쪽 = st.columns([1, 2])

    with 왼쪽:
        st.write("컴퍼스로 작도할 때처럼, 점 B와 점 C를 중심으로 원을 그려 **두 원이 만나는 점**에서 A를 찾습니다.")
        a = st.slider("변 BC의 길이", 1.0, 10.0, 6.0, 0.5)
        b = st.slider("변 CA의 길이", 1.0, 10.0, 5.0, 0.5)
        c = st.slider("변 AB의 길이", 1.0, 10.0, 4.0, 0.5)
        원보기 = st.checkbox("작도 과정(원) 보기", value=True)
        아래보기 = st.checkbox("아래쪽 교점 A'도 보기")

    삼각형 = 세변(a, b, c)

    with 오른쪽:
        fig, ax = 새그림()
        if 원보기:
            ax.add_patch(plt.Circle((0, 0), c, fill=False, linestyle="--", edgecolor=회색))   # B 중심, 반지름 AB
            ax.add_patch(plt.Circle((a, 0), b, fill=False, linestyle="--", edgecolor=회색))   # C 중심, 반지름 CA
        ax.plot([0, a], [0, 0], color=파랑, linewidth=2.2)
        ax.text(-0.35, -0.4, "B", fontsize=13, color=파랑, weight="bold", ha="center")
        ax.text(a + 0.35, -0.4, "C", fontsize=13, color=파랑, weight="bold", ha="center")
        if 삼각형:
            삼각형그리기(ax, 삼각형, 이름=("", "", ""))
            ax.text(삼각형[0][0], 삼각형[0][1] + 0.4, "A", fontsize=13, color=파랑, weight="bold", ha="center")
            변표시(ax, 삼각형, 1, 2, f"{a:g}")
            변표시(ax, 삼각형, 0, 2, f"{b:g}")
            변표시(ax, 삼각형, 0, 1, f"{c:g}")
            if 아래보기:
                뒤집은것 = ((삼각형[0][0], -삼각형[0][1]), 삼각형[1], 삼각형[2])
                삼각형그리기(ax, 뒤집은것, 이름=("", "", ""), 색=빨강, 투명도=0.06, 선="--")
                ax.text(뒤집은것[0][0], 뒤집은것[0][1] - 0.6, "A'", fontsize=13, color=빨강, weight="bold", ha="center")
        제일큰 = max(a, b, c)
        if 원보기:
            ax.set_xlim(-c - 0.8, a + b + 0.8)
            ax.set_ylim(-제일큰 - 0.8, 제일큰 + 0.8)
        else:
            ax.set_xlim(-1, a + 1)
            ax.set_ylim(-1, 제일큰 + 1)
        st.pyplot(fig)
        plt.close(fig)

    if 삼각형 is None:
        나머지합 = a + b + c - 제일큰
        if 제일큰 == 나머지합:
            st.error(f"가장 긴 변({제일큰:g})이 나머지 두 변의 합({나머지합:g})과 같아요. "
                     "두 원이 한 점에서만 만나 세 점이 한 직선 위에 놓이므로 삼각형이 되지 않아요.")
        else:
            st.error(f"가장 긴 변({제일큰:g})이 나머지 두 변의 합({나머지합:g})보다 길어요. "
                     "두 원이 만나지 않아 삼각형이 되지 않아요.")
    else:
        A, B, C = 삼각형
        st.success("두 원이 만나는 점에서 A가 정해졌어요. 세 각의 크기를 보세요.")
        칸1, 칸2, 칸3 = st.columns(3)
        칸1.metric("∠A", f"{각도(A, B, C):.1f}°")
        칸2.metric("∠B", f"{각도(B, A, C):.1f}°")
        칸3.metric("∠C", f"{각도(C, A, B):.1f}°")
        if 아래보기:
            st.info("A'으로 만든 삼각형은 △ABC를 변 BC를 따라 뒤집은 것이에요. 뒤집으면 꼭 포개어지니 같은 삼각형이에요.")

        # [수정] 삼각형이 만들어졌을 때만 예상 피드백이 나오도록 else 블록 안으로 들여쓰기
        if 내예상 == 실제_1:
            st.success(f"예상대로예요. 삼각형이 만들어질 때 세 변의 길이가 주어지면 삼각형은 **{실제_1}**.")
        else:
            st.warning(f"예상과 달라요. 삼각형이 만들어질 때 세 변의 길이가 주어지면 삼각형은 **{실제_1}**.")

    # 작도 과정 애니메이션: 지난 시간에 컴퍼스로 한 작도를 한 단계씩 다시 본다
    st.divider()
    st.subheader("컴퍼스로 작도하는 과정 보기")
    st.write("지난 시간에 컴퍼스와 자로 했던 작도를 떠올리며 **작도 과정 보기**를 눌러 보세요. "
             "아래 막대로 한 단계씩 넘겨 볼 수도 있어요. 위에서 정한 길이 그대로 작도돼요.")
    st.plotly_chart(작도그림(세변작도단계(a, b, c)))

with st.expander("생각해 볼 질문"):
    st.write("1. 세 변의 길이는 그대로 두고, 체크박스를 껐다 켜 보세요. 세 각의 크기가 바뀌나요?")
    st.write("2. 두 삼각형의 세 변의 길이가 각각 같다면, 두 삼각형은 어떤 관계일까요?")
    st.write("3. 삼각형이 만들어지지 않는 세 길이에는 어떤 특징이 있나요?")
    st.write("4. 지난 시간에 직접 작도한 순서와 애니메이션의 순서를 비교해 보세요. 몇 단계에서 점 A의 위치가 정해지나요?")