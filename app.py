import streamlit as st
import pandas as pd
import random
from datetime import datetime, date

# ==============================================================================
# [공통 설정] 웹페이지 탭 레이아웃 및 전체 제목
# ==============================================================================
st.set_page_config(page_title="멀티 헬퍼 웹앱", page_icon="🚀", layout="centered")


# ==============================================================================
# [사이드바] 메뉴 선택 기능
# ==============================================================================
st.sidebar.title("📱 기능 선택")
# 사이드바 라디오 버튼을 이용해 사용자가 원하는 기능을 선택할 수 있게 합니다.
app_mode = st.sidebar.radio("원하는 기능을 골라보세요:", ["🎲 랜덤 활동 추천기", "📅 시험 공부 계획 생성기"])


# ==============================================================================
# [기능 1] 랜덤 활동 추천기
# ==============================================================================
if app_mode == "🎲 랜덤 활동 추천기":
    st.title("🎲 랜덤 활동 추천기")
    st.write("심심할 때 딱! 조건에 맞는 활동을 무작위로 추천해 드립니다.")
    
    # 고정된 활동 데이터
    ACTIVITIES = {
        "실내": {
            "운동": [
                {"name": "홈 트레이닝", "desc": "유튜브에서 15분 전신 운동 영상을 보며 땀을 흘려보세요."},
                {"name": "스트레칭", "desc": "찌뿌둥한 몸을 위해 폼롤러나 요가 매트 위에서 몸을 쭉 늘려보세요."}
            ],
            "취미": [
                {"name": "독서", "desc": "오랫동안 읽지 않고 쌓아둔 책을 한 챕터만 읽어보세요."},
                {"name": "영화 시청", "desc": "넷플릭스나 유튜브에서 보고 싶었던 영화나 다큐멘터리를 감상하세요."},
                {"name": "보드게임", "desc": "가족이나 친구와 함께, 혹은 온라인으로 간단한 보드게임을 즐겨보세요."}
            ],
            "자기계발": [
                {"name": "외국어 공부", "desc": "듀오링고 같은 앱으로 가볍게 새로운 언어를 10분간 학습해보세요."},
                {"name": "일기 쓰기", "desc": "오늘 하루 동안 있었던 일이나 느낀 감정을 다이어리에 적어보세요."}
            ]
        },
        "실외": {
            "운동": [
                {"name": "가벼운 조깅", "desc": "집 주변 공원이나 트랙을 20분 동안 가볍게 뛰어보세요."},
                {"name": "자전거 타기", "desc": "따릉이나 개인 자전거를 타고 바람을 맞으며 동네를 한 바퀴 돌아보세요."}
            ],
            "취미": [
                {"name": "산책하며 사진 찍기", "desc": "동네 길거리에서 마주치는 예쁜 풍경이나 하늘을 카메라에 담아보세요."},
                {"name": "카페 투어", "desc": "한 번도 가보지 않은 새로운 동네 카페에 가서 시원한 음료를 마셔보세요."}
            ],
            "자기계발": [
                {"name": "서점 방문", "desc": "가깝고 조용한 서점에 가서 요즘 어떤 책들이 나왔는지 구경해보세요."}
            ]
        }
    }

    st.subheader("🛠️ 조건을 선택해주세요")
    place = st.radio("장소를 선택하세요:", ["실내", "실외"])
    category = st.selectbox("분야를 선택하세요:", list(ACTIVITIES[place].keys()))

    st.markdown("---")

    if st.button("🎲 활동 추천받기", use_container_width=True):
        selected_list = ACTIVITIES[place][category]
        chosen_activity = random.choice(selected_list)
        
        st.success("🎉 오늘의 추천 활동을 확인해보세요!")
        st.header(f"✨ {chosen_activity['name']}")
        st.write(chosen_activity['desc'])
    else:
        st.info("위의 조건을 선택한 후 '활동 추천받기' 버튼을 눌러주세요!")


# ==============================================================================
# [기능 2] 시험 공부 계획 생성기
# ==============================================================================
elif app_mode == "📅 시험 공부 계획 생성기":
    st.title("📅 시험 공부 계획 생성기")
    st.write("시험 날짜와 과목 정보를 입력하면 남은 기간 동안의 일별 공부 계획을 자동으로 만들어 드립니다.")
    
    st.subheader("📝 시험 및 과목 정보 입력")
    exam_date = st.date_input("시험 날짜를 선택하세요:", min_value=date.today())
    daily_hours = st.number_input("하루에 공부할 수 있는 시간(시간 단위)을 입력하세요:", min_value=1.0, max_value=24.0, value=3.0, step=0.5)
    subjects_input = st.text_input("공부할 과목들을 쉼표(,)로 구분해서 입력하세요:", "국어, 수학, 영어")

    subjects = [sub.strip() for sub in subjects_input.split(",") if sub.strip()]

    # 과목별 중요도 입력창 받기
    subject_weights = {}
    if subjects:
        st.write("---")
        st.write("💡 **과목별 중요도를 선택하세요 (높을수록 더 많은 시간이 배정됩니다):**")
        for sub in subjects:
            subject_weights[sub] = st.slider(f"'{sub}' 과목 중요도", min_value=1, max_value=5, value=3)

    st.markdown("---")

    if st.button("🚀 공부 계획 생성하기", use_container_width=True):
        today = date.today()
        days_left = (exam_date - today).days
        
        if days_left <= 0:
            st.error("🚨 시험 날짜는 오늘 이후여야 합니다! 날짜를 다시 확인해주세요.")
        elif not subjects:
            st.warning("⚠️ 공부할 과목을 최소 한 개 이상 입력해주세요.")
        else:
            st.success(f"🗓️ 시험까지 총 {days_left}일 남았습니다. 계획을 생성합니다!")
            
            total_weight = sum(subject_weights.values())
            plan_data = []
            
            for i in range(days_left):
                current_date = today + pd.Timedelta(days=i)
                for sub in subjects:
                    weight_ratio = subject_weights[sub] / total_weight
                    allocated_hours = round(daily_hours * weight_ratio, 1)
                    
                    plan_data.append({
                        "날짜": current_date.strftime("%Y-%m-%d"),
                        "D-Day": f"D-{days_left - i}",
                        "과목": sub,
                        "할당 시간 (시간)": allocated_hours
                    })
            
            df_plan = pd.DataFrame(plan_data)
            
            st.subheader("📊 맞춤형 일별 공부 계획표")
            st.dataframe(df_plan, use_container_width=True)
            
            # CSV 다운로드 기능
            csv = df_plan.to_csv(index=False).encode('utf-8-sig')
            st.download_button(
                label="📥 공부 계획표 CSV 파일로 다운로드",
                data=csv,
                file_name=f"study_plan_{exam_date}.csv",
                mime="text/csv",
                use_container_width=True
            )