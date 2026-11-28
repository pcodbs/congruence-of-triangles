# common.py : 여러 페이지가 함께 쓰는 코드 모음
# (기억해 둘 값, 삼각형 계산, 그리기 함수)
# 각 페이지 맨 위에서 from common import * 로 불러와 쓴다.

import math
from datetime import datetime

import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import pandas as pd
import streamlit as st


# 그림에 쓸 색
파랑 = "#2563eb"
빨강 = "#dc2626"
초록 = "#16a34a"
회색 = "#9ca3af"

# ---------------------------------------------------------------
# session_state: 페이지를 옮겨 다녀도 지워지지 않게 기억해 둘 값들
# ---------------------------------------------------------------
def 준비():
    """모든 페이지 맨 위에서 부른다. 처음 한 번만 빈 값을 만든다."""
    if "records" not in st.session_state:
        st.session_state.records = []        # 학생이 제출한 예상, 답, 이유를 한 줄씩 쌓아 두는 곳
    if "predictions" not in st.session_state:
        st.session_state.predictions = {}    # ② 페이지에서 조건별로 제출한 예상
    if "solved" not in st.session_state:
        st.session_state.solved = []         # ③ 페이지에서 맞힌 문항 번호
    if "celebrated" not in st.session_state:
        st.session_state.celebrated = False  # 6문항을 다 맞혔을 때 축하를 한 번만 하기 위한 표시
    if "student_id" not in st.session_state:
        st.session_state.student_id = ""     # 첫 화면에서 입력한 학번
    if "student_name" not in st.session_state:
        st.session_state.student_name = ""   # 첫 화면에서 입력한 이름
    # 사이드바 메뉴 아래에 학번과 이름 보여 주기
    if st.session_state.student_id.strip() and st.session_state.student_name.strip():
        st.sidebar.caption(f"학번/이름: {st.session_state.student_id} {st.session_state.student_name}")
    else:
        st.sidebar.caption("첫 화면(app)에서 학번과 이름을 먼저 입력해 주세요.")


def 기록하기(활동, 학생답, 이유, 결과):
    """제출한 내용을 기록 목록에 한 줄 추가한다."""
    st.session_state.records.append({
        "시각": datetime.now().strftime("%H:%M:%S"),
        "학번": st.session_state.student_id,
        "이름": st.session_state.student_name,
        "활동": 활동,
        "학생 답": 학생답,
        "이유": 이유,
        "결과": 결과,
    })


# ---------------------------------------------------------------
# 삼각형 계산: 꼭짓점 B를 (0, 0)에, 변 BC를 x축 위에 놓고 계산한다
# ---------------------------------------------------------------
def 라디안(각):
    return math.radians(각)


def 거리(P, Q):
    return math.dist(P, Q)


def 각도(V, P, Q):
    """꼭짓점 V에서 VP와 VQ가 이루는 각의 크기(도)"""
    a1 = math.atan2(P[1] - V[1], P[0] - V[0])
    a2 = math.atan2(Q[1] - V[1], Q[0] - V[0])
    d = abs(math.degrees(a1 - a2)) % 360
    return 360 - d if d > 180 else d


def 세변(a, b, c):
    """BC=a, CA=b, AB=c 인 삼각형. 만들 수 없으면 None"""
    if a >= b + c or b >= a + c or c >= a + b:
        return None
    x = (c**2 + a**2 - b**2) / (2 * a)       # 점 A의 x좌표
    y = math.sqrt(c**2 - x**2)               # 점 A의 y좌표
    return (x, y), (0, 0), (a, 0)


def 두변끼인각(c, a, B):
    """AB=c, BC=a, ∠B=B 인 삼각형 (∠B는 AB와 BC의 끼인각)"""
    A = (c * math.cos(라디안(B)), c * math.sin(라디안(B)))
    return A, (0, 0), (a, 0)


def 한변양끝각(a, B, C):
    """BC=a, ∠B=B, ∠C=C 인 삼각형. B+C가 180° 이상이면 None"""
    if B + C >= 180:
        return None
    AB = a * math.sin(라디안(C)) / math.sin(라디안(B + C))
    A = (AB * math.cos(라디안(B)), AB * math.sin(라디안(B)))
    return A, (0, 0), (a, 0)


def 두변다른각(c, b, B):
    """AB=c, AC=b, ∠B=B 인 삼각형들 (∠B는 AB와 AC의 끼인각이 아님)
    점 A를 중심으로 반지름 b인 원이 반직선 BC와 만나는 점이 C가 된다. 0개, 1개, 2개가 나올 수 있다."""
    A = (c * math.cos(라디안(B)), c * math.sin(라디안(B)))
    남는것 = b**2 - A[1] ** 2
    if 남는것 < -1e-9:
        return []
    r = math.sqrt(max(남는것, 0))
    if r < 1e-6:                              # 원이 반직선에 딱 붙는 경우는 한 점
        후보 = [A[0]]
    else:
        후보 = [A[0] + r, A[0] - r]
    return [(A, (0, 0), (x, 0)) for x in 후보 if x > 1e-6]


def 옮기기(삼각형, 회전각=0, 뒤집기=False, 이동=(0, 0)):
    """모양과 크기는 그대로 두고 뒤집고, 돌리고, 옮긴다."""
    결과 = []
    t = 라디안(회전각)
    for x, y in 삼각형:
        if 뒤집기:
            x = -x
        x2 = x * math.cos(t) - y * math.sin(t) + 이동[0]
        y2 = x * math.sin(t) + y * math.cos(t) + 이동[1]
        결과.append((x2, y2))
    return tuple(결과)


# ---------------------------------------------------------------
# 그리기 (matplotlib)
# ---------------------------------------------------------------
def 새그림(가로=6.4, 세로=4.4):
    fig, ax = plt.subplots(figsize=(가로, 세로))
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def 크기(삼각형):
    xs = [p[0] for p in 삼각형]
    ys = [p[1] for p in 삼각형]
    return max(max(xs) - min(xs), max(ys) - min(ys), 1)


def 무게중심(삼각형):
    return (sum(p[0] for p in 삼각형) / 3, sum(p[1] for p in 삼각형) / 3)


def 바깥쪽(점, 중심, 거리값):
    """중심에서 점 쪽으로 조금 더 나간 위치 (글자를 도형 바깥에 쓰기 위해)"""
    dx, dy = 점[0] - 중심[0], 점[1] - 중심[1]
    길이 = math.hypot(dx, dy) or 1
    return 점[0] + dx / 길이 * 거리값, 점[1] + dy / 길이 * 거리값


def 삼각형그리기(ax, 삼각형, 이름=("A", "B", "C"), 색=파랑, 투명도=0.13, 선="-"):
    ax.add_patch(plt.Polygon(삼각형, closed=True, facecolor=색, alpha=투명도))
    ax.add_patch(plt.Polygon(삼각형, closed=True, fill=False, edgecolor=색, linewidth=2.2, linestyle=선))
    G = 무게중심(삼각형)
    for 점, 글자 in zip(삼각형, 이름):
        if 글자:
            ax.text(*바깥쪽(점, G, 0.07 * 크기(삼각형)), 글자, fontsize=13, color=색,
                    weight="bold", ha="center", va="center")


def 변표시(ax, 삼각형, i, j, 글자):
    G = 무게중심(삼각형)
    M = ((삼각형[i][0] + 삼각형[j][0]) / 2, (삼각형[i][1] + 삼각형[j][1]) / 2)
    ax.text(*바깥쪽(M, G, 0.07 * 크기(삼각형)), 글자, fontsize=11, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.85))


def 각표시(ax, 삼각형, k, 글자):
    """k번째 꼭짓점의 각에 호를 그리고 크기를 쓴다."""
    V = 삼각형[k]
    P, Q = 삼각형[(k + 1) % 3], 삼각형[(k + 2) % 3]
    a1 = math.degrees(math.atan2(P[1] - V[1], P[0] - V[0]))
    a2 = math.degrees(math.atan2(Q[1] - V[1], Q[0] - V[0]))
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    r = 0.12 * min(거리(V, P), 거리(V, Q), 크기(삼각형))
    ax.add_patch(Arc(V, 2 * r, 2 * r, theta1=a1, theta2=a2, linewidth=1.6))
    가운데 = 라디안(a1 + ((a2 - a1) % 360) / 2)
    ax.text(V[0] + 2.1 * r * math.cos(가운데), V[1] + 2.1 * r * math.sin(가운데), 글자,
            fontsize=10, ha="center", va="center")


def 여백맞추기(ax, 여백=0.8):
    ax.relim()
    ax.autoscale_view()
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    ax.set_xlim(x0 - 여백, x1 + 여백)
    ax.set_ylim(y0 - 여백, y1 + 여백)


# ---------------------------------------------------------------
# 포개 보기 애니메이션 (plotly)
# △DEF를 뒤집고 → 돌리고 → 옮겨서 꼭짓점 E를 B에, 변 ED를 변 BA 방향에 맞춘다.
# ---------------------------------------------------------------
def 방향(삼각형):
    """꼭짓점 순서가 시계 반대 방향이면 +, 시계 방향이면 - (넓이 공식의 부호)"""
    (x1, y1), (x2, y2), (x3, y3) = 삼각형
    return (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)


def 돌리기(삼각형, 각, 중심):
    """중심을 기준으로 각(도)만큼 돌린다."""
    t = 라디안(각)
    결과 = []
    for x, y in 삼각형:
        dx, dy = x - 중심[0], y - 중심[1]
        결과.append((중심[0] + dx * math.cos(t) - dy * math.sin(t),
                    중심[1] + dx * math.sin(t) + dy * math.cos(t)))
    return tuple(결과)


def 포개기_단계(왼, 오, 칸수=12):
    """오른쪽 삼각형(△DEF)이 왼쪽 삼각형(△ABC)으로 움직이는 동안의 모습들을 차례로 모은다."""
    모습들 = [오]
    지금 = 오

    # 1) 뒤집기: 두 삼각형의 꼭짓점 도는 방향이 다르면 좌우로 뒤집는다
    if 방향(지금) * 방향(왼) < 0:
        G = 무게중심(지금)
        for i in range(1, 칸수 + 1):
            s = 1 - 2 * i / 칸수                      # 1에서 -1까지 줄어들며 납작해졌다가 뒤집힌다
            모습들.append(tuple((G[0] + s * (x - G[0]), y) for x, y in 지금))
        지금 = 모습들[-1]

    # 2) 돌리기: 변 ED가 변 BA와 같은 방향이 되도록 무게중심을 기준으로 돌린다
    A, B = 왼[0], 왼[1]
    D, E = 지금[0], 지금[1]
    목표각 = math.degrees(math.atan2(A[1] - B[1], A[0] - B[0]))
    지금각 = math.degrees(math.atan2(D[1] - E[1], D[0] - E[0]))
    돌릴각 = (목표각 - 지금각 + 180) % 360 - 180         # -180° ~ 180° 사이로 맞추기 (가까운 쪽으로 돌기)
    G = 무게중심(지금)
    for i in range(1, 칸수 + 1):
        모습들.append(돌리기(지금, 돌릴각 * i / 칸수, G))
    지금 = 모습들[-1]

    # 3) 옮기기: 꼭짓점 E가 꼭짓점 B에 오도록 평행이동
    dx, dy = B[0] - 지금[1][0], B[1] - 지금[1][1]
    for i in range(1, 칸수 + 1):
        모습들.append(tuple((x + dx * i / 칸수, y + dy * i / 칸수) for x, y in 지금))
    return 모습들


def 포개기그림(왼, 오):
    """plotly로 '포개 보기' 애니메이션 그림을 만든다. (재생 버튼, 처음으로 버튼 포함)"""
    import plotly.graph_objects as go

    모습들 = 포개기_단계(왼, 오)

    def 다각형(T, 선색, 채움색):
        return go.Scatter(x=[p[0] for p in T] + [T[0][0]], y=[p[1] for p in T] + [T[0][1]],
                          mode="lines", fill="toself", line=dict(color=선색, width=3),
                          fillcolor=채움색, hoverinfo="skip", showlegend=False)

    def 글자(T, 이름들, 색, 거리비=0.08):
        G = 무게중심(T)
        위치 = [바깥쪽(p, G, 거리비 * 크기(T)) for p in T]
        return go.Scatter(x=[p[0] for p in 위치], y=[p[1] for p in 위치], mode="text", text=list(이름들),
                          textfont=dict(size=17, color=색), hoverinfo="skip", showlegend=False)

    처음 = [다각형(왼, 파랑, "rgba(37,99,235,0.15)"), 글자(왼, "ABC", 파랑),
           다각형(오, 빨강, "rgba(220,38,38,0.25)"), 글자(오, "DEF", 빨강, 0.18)]
    # 프레임마다 3번째, 4번째 그림(△DEF와 글자)만 바뀐다
    프레임 = [go.Frame(name=str(i), traces=[2, 3],
                     data=[다각형(T, 빨강, "rgba(220,38,38,0.25)"), 글자(T, "DEF", 빨강, 0.18)])   # D, E, F는 A, B, C보다 조금 더 바깥에 써서 겹치지 않게
            for i, T in enumerate(모습들)]

    # 모든 모습이 화면에 들어오도록 범위 정하기
    xs = [p[0] for T in 모습들 + [왼] for p in T]
    ys = [p[1] for T in 모습들 + [왼] for p in T]
    여백 = 1.2
    fig = go.Figure(data=처음, frames=프레임)
    fig.update_layout(
        height=430, margin=dict(l=10, r=10, t=10, b=60), plot_bgcolor="white",
        xaxis=dict(range=[min(xs) - 여백, max(xs) + 여백], visible=False),
        yaxis=dict(range=[min(ys) - 여백, max(ys) + 여백], visible=False, scaleanchor="x"),
        updatemenus=[dict(
            type="buttons", direction="left", x=0, y=-0.05, xanchor="left", yanchor="top", showactive=False,
            buttons=[
                dict(label="포개 보기", method="animate",
                     args=[None, dict(frame=dict(duration=70, redraw=True), transition=dict(duration=0),
                                      fromcurrent=False, mode="immediate")]),
                dict(label="처음으로", method="animate",
                     args=[["0"], dict(frame=dict(duration=0, redraw=True), transition=dict(duration=0),
                                       mode="immediate")]),
            ])],
    )
    return fig


# ---------------------------------------------------------------
# 작도 과정 애니메이션 (plotly)
# 지난 시간에 컴퍼스와 자로 했던 작도를 한 단계씩 보여 준다.
# ---------------------------------------------------------------
def 작도그림(단계들, 칸수=10):
    import plotly.graph_objects as go

    def 요소그리기(요소, p, 그리는중):
        """요소 하나를 p(0: 안 보임 ~ 1: 다 그림)만큼 그린 plotly 그림 조각들"""
        종류 = 요소["종류"]
        if 종류 == "선":
            P, Q = 요소["시작점"], 요소["끝점"]
            xs, ys = [], []
            if p > 0:
                xs = [P[0], P[0] + (Q[0] - P[0]) * p]
                ys = [P[1], P[1] + (Q[1] - P[1]) * p]
            return [go.Scatter(x=xs, y=ys, mode="lines", hoverinfo="skip", showlegend=False,
                               line=dict(color=요소["색"], width=1.5 if 요소.get("점선") else 3,
                                         dash="dash" if 요소.get("점선") else "solid"))]
        if 종류 == "호":
            O, r = 요소["중심"], 요소["반지름"]
            각1, 각2 = 요소["시작각"], 요소["시작각"] + (요소["끝각"] - 요소["시작각"]) * p
            xs, ys = [], []
            if p > 0:
                개수 = max(2, int(abs(각2 - 각1) / 3) + 2)          # 3°마다 한 점씩 찍어 곡선 만들기
                for i in range(개수):
                    t = 라디안(각1 + (각2 - 각1) * i / (개수 - 1))
                    xs.append(O[0] + r * math.cos(t))
                    ys.append(O[1] + r * math.sin(t))
            조각 = [go.Scatter(x=xs, y=ys, mode="lines", hoverinfo="skip", showlegend=False,
                             line=dict(color=요소["색"], width=2))]
            # 컴퍼스 다리: 원을 그리는 동안에만 중심에서 연필 끝까지 점선으로 보여 준다
            cx, cy = [], []
            if 요소.get("컴퍼스") and 그리는중 and xs:
                cx, cy = [O[0], xs[-1]], [O[1], ys[-1]]
            조각.append(go.Scatter(x=cx, y=cy, mode="lines+markers", hoverinfo="skip", showlegend=False,
                                 line=dict(color="#f59e0b", width=2, dash="dot"), marker=dict(size=7, color="#f59e0b")))
            return 조각
        if 종류 == "점":
            보임 = p >= 1 if 요소.get("끝에") else p > 0    # "끝에"가 있으면 그 단계 선을 다 그린 뒤에 나타난다
            P = 요소["위치"]
            return [go.Scatter(x=[P[0]] if 보임 else [], y=[P[1]] if 보임 else [], mode="markers+text",
                               text=[요소["이름"]] if 보임 else [], textposition=요소.get("글자위치", "top center"),
                               textfont=dict(size=17, color=요소["색"]), marker=dict(size=9, color=요소["색"]),
                               hoverinfo="skip", showlegend=False)]
        # 채움
        꼭짓점 = 요소["꼭짓점"]
        xs = [P[0] for P in 꼭짓점] + [꼭짓점[0][0]] if p > 0 else []
        ys = [P[1] for P in 꼭짓점] + [꼭짓점[0][1]] if p > 0 else []
        return [go.Scatter(x=xs, y=ys, mode="lines", fill="toself", fillcolor=요소["색"],
                           line=dict(width=0), hoverinfo="skip", showlegend=False)]

    def 한장면(지금단계, 진행):
        """지금단계 이전 단계는 다 그리고, 지금단계는 진행만큼, 이후 단계는 안 그린 장면"""
        조각들 = []
        for k, (_, 요소들) in enumerate(단계들):
            for 요소 in 요소들:
                p = 1 if k < 지금단계 else (진행 if k == 지금단계 else 0)
                조각들 += 요소그리기(요소, p, k == 지금단계 and 진행 < 1)
        return 조각들

    # 프레임 만들기: 0번은 빈 화면, 그다음 단계마다 여러 장
    프레임 = [go.Frame(name="0", data=한장면(0, 0), layout=dict(title=dict(text="작도를 시작합니다")))]
    단계끝 = []                                         # 각 단계가 끝나는 프레임 번호 (막대에 쓸 것)
    for k, (설명, 요소들) in enumerate(단계들):
        그릴것 = any(e["종류"] in ("선", "호") for e in 요소들)
        n = 칸수 if 그릴것 else 4                       # 선이나 호가 없으면 잠깐 멈춰 보여 주기만
        for i in range(1, n + 1):
            프레임.append(go.Frame(name=str(len(프레임)), data=한장면(k, i / n),
                                   layout=dict(title=dict(text=f"{k + 1}단계. {설명}"))))
        단계끝.append(len(프레임) - 1)

    # 모든 요소가 화면에 들어오도록 범위 정하기
    xs, ys = [], []
    for _, 요소들 in 단계들:
        for e in 요소들:
            for 조각 in 요소그리기(e, 1, False):
                xs += list(조각["x"] or [])
                ys += list(조각["y"] or [])
    여백 = 1.0

    # [수정] 학생이 먼저 어떻게 그려질지 예상할 수 있도록 빈 화면(한장면(0, 0))에서 시작
    fig = go.Figure(data=한장면(0, 0), frames=프레임)
    fig.update_layout(
        title=dict(text="어떻게 그려질지 떠올려 본 뒤 '작도 과정 보기'를 눌러 보세요", font=dict(size=15), x=0.02),
        height=500, margin=dict(l=10, r=10, t=50, b=10), plot_bgcolor="white",
        xaxis=dict(range=[min(xs) - 여백, max(xs) + 여백], visible=False),
        yaxis=dict(range=[min(ys) - 여백, max(ys) + 여백], visible=False, scaleanchor="x"),
        updatemenus=[dict(
            type="buttons", direction="left", x=0, y=0, xanchor="left", yanchor="top",
            pad=dict(t=10, r=10), showactive=False,
            buttons=[
                # [수정] 중1 학생이 컴퍼스 작도 과정을 충분히 따라갈 수 있도록 재생 속도를 80 -> 140으로 조정
                dict(label="작도 과정 보기", method="animate",
                     args=[None, dict(frame=dict(duration=140, redraw=True), transition=dict(duration=0),
                                      fromcurrent=False, mode="immediate")]),
                dict(label="멈춤", method="animate",
                     args=[[None], dict(frame=dict(duration=0, redraw=False), transition=dict(duration=0),
                                        mode="immediate")]),
            ])],
        sliders=[dict(
            x=0.3, y=0, len=0.7, xanchor="left", yanchor="top", pad=dict(t=10),
            currentvalue=dict(visible=False),
            steps=[dict(label=f"{k + 1}단계", method="animate",
                        args=[[str(끝)], dict(frame=dict(duration=0, redraw=True), transition=dict(duration=0),
                                             mode="immediate")])
                   for k, 끝 in enumerate(단계끝)])],
    )
    return fig


def 방향각(P, Q):
    """P에서 Q를 바라보는 방향의 각(도)"""
    return math.degrees(math.atan2(Q[1] - P[1], Q[0] - P[0]))


# [수정] 이하 작도 단계 설명 문구들을 중1 수학 교과서 표현에 맞춰 수정 및 반직선 끝점 X, Y 표기("끝에": True 포함) 추가
def 세변작도단계(a, b, c):
    """세 변 BC=a, CA=b, AB=c가 주어졌을 때의 작도 순서"""
    B, C = (0, 0), (a, 0)
    삼각형 = 세변(a, b, c)
    단계 = [(f"길이가 {a:g}인 선분 BC를 작도한다",
             [{"종류": "선", "시작점": B, "끝점": C, "색": 파랑},
              {"종류": "점", "위치": B, "이름": "B", "색": 파랑, "글자위치": "bottom left"},
              {"종류": "점", "위치": C, "이름": "C", "색": 파랑, "글자위치": "bottom right"}])]
    if 삼각형:
        A = 삼각형[0]
        tB, tC = 방향각(B, A), 방향각(C, A)
        단계 += [
            (f"점 B를 중심으로 반지름의 길이가 {c:g}인 원을 그린다",
             [{"종류": "호", "중심": B, "반지름": c, "시작각": tB - 40, "끝각": tB + 40, "색": 회색, "컴퍼스": True}]),
            (f"점 C를 중심으로 반지름의 길이가 {b:g}인 원을 그린다",
             [{"종류": "호", "중심": C, "반지름": b, "시작각": tC + 40, "끝각": tC - 40, "색": 회색, "컴퍼스": True}]),
            ("두 원의 교점을 A라 한다",
             [{"종류": "점", "위치": A, "이름": "A", "색": 파랑}]),
            ("두 점 A, B와 두 점 A, C를 각각 선분으로 이으면 △ABC가 완성된다",
             [{"종류": "선", "시작점": A, "끝점": B, "색": 파랑},
              {"종류": "선", "시작점": A, "끝점": C, "색": 파랑},
              {"종류": "채움", "꼭짓점": [A, B, C], "색": "rgba(37,99,235,0.12)"}]),
        ]
    else:
        단계 += [
            (f"점 B를 중심으로 반지름의 길이가 {c:g}인 원을 그린다",
             [{"종류": "호", "중심": B, "반지름": c, "시작각": 0, "끝각": 180, "색": 회색, "컴퍼스": True}]),
            (f"점 C를 중심으로 반지름의 길이가 {b:g}인 원을 그린다",
             [{"종류": "호", "중심": C, "반지름": b, "시작각": 180, "끝각": 0, "색": 회색, "컴퍼스": True}]),
            ("두 원이 선분 BC 위의 한 점에서만 만나므로 삼각형을 작도할 수 없다"
             if max(a, b, c) == a + b + c - max(a, b, c) else
             "두 원이 만나지 않아 교점 A가 생기지 않으므로 삼각형을 작도할 수 없다", []),
        ]
    return 단계


def 두변끼인각작도단계(c, a, B각):
    """AB=c, BC=a, ∠B가 주어졌을 때의 작도 순서"""
    B, C = (0, 0), (a, 0)
    A = 두변끼인각(c, a, B각)[0]
    길이 = max(a, c) * 1.3
    끝 = (길이 * math.cos(라디안(B각)), 길이 * math.sin(라디안(B각)))
    return [
        (f"길이가 {a:g}인 선분 BC를 작도한다",
         [{"종류": "선", "시작점": B, "끝점": C, "색": 파랑},
          {"종류": "점", "위치": B, "이름": "B", "색": 파랑, "글자위치": "bottom left"},
          {"종류": "점", "위치": C, "이름": "C", "색": 파랑, "글자위치": "bottom right"}]),
        (f"선분 BC를 한 변으로 하고 크기가 {B각}°인 ∠XBC를 작도한다",
         [{"종류": "선", "시작점": B, "끝점": 끝, "색": 회색, "점선": True},
          {"종류": "호", "중심": B, "반지름": 0.15 * min(a, c), "시작각": 0, "끝각": B각, "색": "black"},
          {"종류": "점", "위치": 끝, "이름": "X", "색": 회색, "글자위치": "top right", "끝에": True}]),
        (f"점 B를 중심으로 반지름의 길이가 {c:g}인 원을 그려 반직선 BX와 만나는 점을 찾는다",
         [{"종류": "호", "중심": B, "반지름": c, "시작각": B각 - 30, "끝각": B각 + 30, "색": 회색, "컴퍼스": True}]),
        ("그 교점을 A라 한다 (끼인각이므로 점 A는 하나로 정해진다)",
         [{"종류": "점", "위치": A, "이름": "A", "색": 파랑}]),
        ("두 점 A, C를 선분으로 이으면 △ABC가 완성된다",
         [{"종류": "선", "시작점": A, "끝점": B, "색": 파랑},
          {"종류": "선", "시작점": A, "끝점": C, "색": 파랑},
          {"종류": "채움", "꼭짓점": [A, B, C], "색": "rgba(37,99,235,0.12)"}]),
    ]


def 두변다른각작도단계(c, b, B각):
    """AB=c, AC=b, ∠B가 주어졌을 때의 작도 순서 (∠B는 끼인각이 아님)"""
    B = (0, 0)
    A = (c * math.cos(라디안(B각)), c * math.sin(라디안(B각)))
    목록 = 두변다른각(c, b, B각)
    오른끝 = max([T[2][0] for T in 목록] + [A[0] + b, c]) + 1
    단계 = [
        ("점 B를 시작점으로 하는 반직선 BX를 긋는다",
         [{"종류": "선", "시작점": B, "끝점": (오른끝, 0), "색": 회색, "점선": True},
          {"종류": "점", "위치": B, "이름": "B", "색": 파랑, "글자위치": "bottom left"},
          {"종류": "점", "위치": (오른끝, 0), "이름": "X", "색": 회색, "글자위치": "top right", "끝에": True}]),
        (f"∠B의 크기가 {B각}°가 되도록 길이가 {c:g}인 선분 BA를 작도한다",
         [{"종류": "선", "시작점": B, "끝점": A, "색": "black"},
          {"종류": "호", "중심": B, "반지름": 0.15 * c, "시작각": 0, "끝각": B각, "색": "black"},
          {"종류": "점", "위치": A, "이름": "A", "색": 파랑, "끝에": True}]),
        (f"점 A를 중심으로 반지름의 길이가 {b:g}인 원을 그린다",
         [{"종류": "호", "중심": A, "반지름": b, "시작각": 180, "끝각": 360, "색": 회색, "컴퍼스": True}]),
    ]
    if len(목록) == 2:
        C1, C2 = 목록[0][2], 목록[1][2]
        단계 += [
            ("원이 반직선 BX와 두 점에서 만나므로 교점이 C와 C' 두 개 생긴다",
             [{"종류": "점", "위치": C1, "이름": "C", "색": 파랑, "글자위치": "bottom right"},
              {"종류": "점", "위치": C2, "이름": "C'", "색": 빨강, "글자위치": "bottom center"}]),
            ("점 A와 두 교점을 각각 선분으로 이으면 서로 다른 삼각형이 두 개 작도된다",
             [{"종류": "선", "시작점": A, "끝점": C1, "색": 파랑},
              {"종류": "선", "시작점": A, "끝점": C2, "색": 빨강},
              {"종류": "채움", "꼭짓점": [A, B, C1], "색": "rgba(37,99,235,0.10)"},
              {"종류": "채움", "꼭짓점": [A, B, C2], "색": "rgba(220,38,38,0.15)"}]),
        ]
    elif len(목록) == 1:
        C1 = 목록[0][2]
        단계 += [
            ("이 경우 원이 반직선 BX와 한 점에서만 만나므로 교점을 C라 한다",
             [{"종류": "점", "위치": C1, "이름": "C", "색": 파랑, "글자위치": "bottom right"}]),
            ("두 점 A, C를 선분으로 이으면 삼각형이 하나 작도된다 (길이를 바꾸면 두 개가 생길 수 있다)",
             [{"종류": "선", "시작점": A, "끝점": C1, "색": 파랑},
              {"종류": "채움", "꼭짓점": [A, B, C1], "색": "rgba(37,99,235,0.12)"}]),
        ]
    else:
        단계 += [("원이 반직선 BX와 만나지 않아 교점 C가 생기지 않으므로 삼각형을 작도할 수 없다", [])]
    return 단계


def 한변양끝각작도단계(a, B각, C각):
    """BC=a, ∠B, ∠C가 주어졌을 때의 작도 순서"""
    B, C = (0, 0), (a, 0)
    삼각형 = 한변양끝각(a, B각, C각)
    길이 = (max(거리(B, 삼각형[0]), 거리(C, 삼각형[0])) * 1.3) if 삼각형 else a * 1.2
    끝B = (길이 * math.cos(라디안(B각)), 길이 * math.sin(라디안(B각)))
    끝C = (a + 길이 * math.cos(라디안(180 - C각)), 길이 * math.sin(라디안(180 - C각)))
    단계 = [
        (f"길이가 {a:g}인 선분 BC를 작도한다",
         [{"종류": "선", "시작점": B, "끝점": C, "색": 파랑},
          {"종류": "점", "위치": B, "이름": "B", "색": 파랑, "글자위치": "bottom left"},
          {"종류": "점", "위치": C, "이름": "C", "색": 파랑, "글자위치": "bottom right"}]),
        (f"선분 BC를 한 변으로 하고 크기가 {B각}°인 ∠XBC를 작도한다",
         [{"종류": "선", "시작점": B, "끝점": 끝B, "색": 회색, "점선": True},
          {"종류": "호", "중심": B, "반지름": 0.15 * a, "시작각": 0, "끝각": B각, "색": "black"},
          {"종류": "점", "위치": 끝B, "이름": "X", "색": 회색, "글자위치": "top right", "끝에": True}]),
        (f"선분 BC를 한 변으로 하고 크기가 {C각}°인 ∠YCB를 작도한다",
         [{"종류": "선", "시작점": C, "끝점": 끝C, "색": 회색, "점선": True},
          {"종류": "호", "중심": C, "반지름": 0.15 * a, "시작각": 180, "끝각": 180 - C각, "색": "black"},
          {"종류": "점", "위치": 끝C, "이름": "Y", "색": 회색, "글자위치": "top left", "끝에": True}]),
    ]
    if 삼각형:
        A = 삼각형[0]
        단계 += [
            ("두 반직선 BX와 CY의 교점을 A라 한다 (교점은 하나로 정해진다)",
             [{"종류": "점", "위치": A, "이름": "A", "색": 파랑}]),
            ("두 점 A, B와 두 점 A, C를 각각 선분으로 이으면 △ABC가 완성된다",
             [{"종류": "선", "시작점": A, "끝점": B, "색": 파랑},
              {"종류": "선", "시작점": A, "끝점": C, "색": 파랑},
              {"종류": "채움", "꼭짓점": [A, B, C], "색": "rgba(37,99,235,0.12)"}]),
        ]
    else:
        단계 += [(f"∠B + ∠C = {B각 + C각}°이므로 두 반직선이 만나지 않아 삼각형을 작도할 수 없다", [])]
    return 단계