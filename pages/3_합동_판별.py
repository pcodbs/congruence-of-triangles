# ③ 두 삼각형이 합동인지 판별하기 (6문항)
import math

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from common import *   # 함께 쓰는 계산·그리기 함수 불러오기

st.set_page_config(page_title="③ 합동 판별", layout="wide")
준비()

보기 = ["SSS 합동", "SAS 합동", "ASA 합동", "합동이라고 할 수 없다"]

큰쪽, 작은쪽 = 두변다른각(6, 4.5, 40)       # 문항 2에 쓸 서로 다른 두 삼각형
문항들 = [
    {"조건": r"\overline{AB}=\overline{DE}=5,\quad \overline{BC}=\overline{EF}=7,\quad \angle B=\angle E=50^\circ",
     "왼쪽": 두변끼인각(5, 7, 50), "오른쪽": 옮기기(두변끼인각(5, 7, 50), 25, True),
     "변": [(0, 1, "5"), (1, 2, "7")], "각": [(1, "50°")],
     "정답": "SAS 합동", "풀이": "두 변 AB, BC와 그 끼인각 ∠B가 각각 같아요.",
     "힌트": {"ASA 합동": "주어진 것은 변 2개와 각 1개예요. ASA는 변 1개와 그 양 끝 각이 필요해요."}},
    {"조건": r"\overline{AB}=\overline{DE}=6,\quad \overline{AC}=\overline{DF}=4.5,\quad \angle B=\angle E=40^\circ",
     # [수정] 꼭짓점 E 근처 40° 글자 겹침 방지를 위해 회전각을 0에서 150으로 조정
     "왼쪽": 큰쪽, "오른쪽": 옮기기(작은쪽, 150, True),
     "변": [(0, 1, "6"), (0, 2, "4.5")], "각": [(1, "40°")],
     "정답": "합동이라고 할 수 없다",
     "풀이": f"∠B는 AB와 AC 사이의 각이 아니에요. 실제로 BC는 약 {거리(큰쪽[1], 큰쪽[2]):.2f}, "
            f"EF는 약 {거리(작은쪽[1], 작은쪽[2]):.2f}로 달라요.",
     "힌트": {"SAS 합동": "∠B는 두 변 AB, AC 사이의 끼인각이 아니에요. ② 페이지에서 '두 변과 끼인각이 아닌 한 각'을 다시 보세요."}},
    {"조건": r"\overline{BC}=\overline{EF}=6,\quad \angle B=\angle E=45^\circ,\quad \angle C=\angle F=60^\circ",
     "왼쪽": 한변양끝각(6, 45, 60), "오른쪽": 옮기기(한변양끝각(6, 45, 60), 180, True),
     "변": [(1, 2, "6")], "각": [(1, "45°"), (2, "60°")],
     "정답": "ASA 합동", "풀이": "한 변 BC와 그 양 끝 각 ∠B, ∠C가 각각 같아요.",
     "힌트": {"SAS 합동": "주어진 것은 변 1개와 각 2개예요. SAS는 변 2개와 그 끼인각이에요."}},
    {"조건": r"\angle A=\angle D=70^\circ,\quad \angle B=\angle E=50^\circ,\quad \angle C=\angle F=60^\circ",
     "왼쪽": 한변양끝각(4, 50, 60), "오른쪽": 옮기기(한변양끝각(6, 50, 60), 10),
     "변": [], "각": [(0, "70°"), (1, "50°"), (2, "60°")],
     "정답": "합동이라고 할 수 없다", "풀이": "세 각이 같으면 모양은 같아도 크기는 다를 수 있어요. 그림에서 BC=4, EF=6이에요.",
     "힌트": {"ASA 합동": "ASA에는 길이가 같은 변이 하나 꼭 있어야 해요. 여기에는 변의 길이 정보가 없어요."}},
    {"조건": r"\overline{AB}=\overline{DE}=4,\quad \overline{BC}=\overline{EF}=6,\quad \overline{CA}=\overline{FD}=5",
     "왼쪽": 세변(6, 5, 4), "오른쪽": 옮기기(세변(6, 5, 4), 120),
     "변": [(0, 1, "4"), (1, 2, "6"), (0, 2, "5")], "각": [],
     "정답": "SSS 합동", "풀이": "대응하는 세 변의 길이가 각각 같아요. 돌려 놓아도 합동이에요.",
     "힌트": {}},
    {"조건": r"\overline{BC}=\overline{EF}=6,\quad \angle A=\angle D=70^\circ,\quad \angle B=\angle E=50^\circ",
     "왼쪽": 한변양끝각(6, 50, 60), "오른쪽": 옮기기(한변양끝각(6, 50, 60), 200, True),
     "변": [(1, 2, "6")], "각": [(0, "70°"), (1, "50°")],
     "정답": "ASA 합동", "풀이": "∠C = ∠F = 180° − 70° − 50° = 60°이므로 한 변 BC와 그 양 끝 각 ∠B, ∠C가 각각 같아요.",
     "힌트": {"합동이라고 할 수 없다": "∠A는 변 BC의 양 끝 각이 아니지만, 세 각의 크기의 합을 이용하면 나머지 한 각을 구할 수 있어요."}},
]


# 합동이 아닌 문항에서 포개 본 뒤 보여 줄 설명
포개기설명 = {
    2: "D는 A에, E는 B에 맞았지만 F는 C와 다른 곳에 놓여요. 변 EF(약 2.28)와 변 BC(약 6.91)의 길이가 다르기 때문이에요.",
    4: "세 각이 같아서 변들이 같은 방향으로 겹치지만, △DEF가 더 커서 꼭 맞게 포개어지지 않아요.",
}


def 나란히(문항):
    """왼쪽 △ABC와, 그 오른쪽 옆으로 옮겨 놓은 △DEF를 돌려준다."""
    왼 = 문항["왼쪽"]
    오 = 문항["오른쪽"]
    dx = max(p[0] for p in 왼) - min(p[0] for p in 오) + 2
    dy = min(p[1] for p in 왼) - min(p[1] for p in 오)
    return 왼, 옮기기(오, 0, False, (dx, dy))


def 두삼각형그림(문항):
    왼, 오 = 나란히(문항)
    fig, ax = 새그림(8, 3.8)
    for T, 이름, 색 in [(왼, ("A", "B", "C"), 파랑), (오, ("D", "E", "F"), 빨강)]:
        삼각형그리기(ax, T, 이름, 색)
        for i, j, 글자 in 문항["변"]:
            변표시(ax, T, i, j, 글자)
        for k, 글자 in 문항["각"]:
            각표시(ax, T, k, 글자)
    여백맞추기(ax)
    return fig


st.header("두 삼각형은 합동일까?")
번호 = st.radio("문항", [1, 2, 3, 4, 5, 6], horizontal=True, format_func=lambda n: f"{n}번")
문항 = 문항들[번호 - 1]

st.write(f"**{번호}번.** △ABC와 △DEF에서")
st.latex(문항["조건"])
fig = 두삼각형그림(문항)
st.pyplot(fig)
plt.close(fig)

with st.form(f"문항_{번호}"):
    답 = st.radio("두 삼각형은 어떤 관계일까요?", 보기, index=None, horizontal=True)
    근거 = st.text_input("판단 근거: 어떤 변과 어떤 각이 같은지 써 보세요.")
    확인 = st.form_submit_button("확인하기")

if 확인:
    if 답 is None:
        st.warning("답을 먼저 골라 주세요.")
    # [수정] 판단 근거를 비워 둔 채 무작위로 찍어 포개 보기를 여는 것을 막기 위한 검증 추가
    elif not 근거.strip():
        st.warning("판단 근거(어떤 변이나 각이 같은지)를 먼저 써 주세요.")
    elif 답 == 문항["정답"]:
        st.success(f"맞았어요. {문항['풀이']}")
        if 번호 not in st.session_state.solved:
            st.session_state.solved.append(번호)
        기록하기(f"③ {번호}번", 답, 근거, "정답")
    else:
        st.error(f"'{답}'은(는) 아니에요. 다시 생각해 보세요.")
        st.info(문항["힌트"].get(답, "주어진 각이 두 변 사이에 있는지(끼인각), 변의 양 끝에 있는지 확인해 보세요."))
        기록하기(f"③ {번호}번", 답, 근거, "오답")

# 포개 보기: 이 문항을 맞힌 뒤에만 열린다
st.divider()
st.subheader("포개 보기")
if 번호 in st.session_state.solved:
    st.write("△DEF를 뒤집고, 돌리고, 옮겨서 꼭짓점 E를 B에, 변 ED를 변 BA 위에 맞춰 봅니다. "
             "아래 **포개 보기** 버튼을 누르세요.")
    왼, 오 = 나란히(문항)
    st.plotly_chart(포개기그림(왼, 오))
    if 번호 in 포개기설명:
        st.info(포개기설명[번호])
    else:
        st.success("세 꼭짓점이 모두 꼭 맞게 포개어져요. 그래서 두 삼각형은 합동이에요.")
else:
    st.caption("이 문항을 맞히면 포개 보기가 열려요.")

맞힌수 = len(st.session_state.solved)
st.metric("맞힌 문항", f"{맞힌수} / 6")
if 맞힌수 == 6 and not st.session_state.celebrated:
    st.balloons()
    st.session_state.celebrated = True