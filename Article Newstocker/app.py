import streamlit as st
import pymysql

# ✅ set_page_config는 여기 한 번만!
st.set_page_config(
    page_title="로그인 페이지",
    layout="wide",
    initial_sidebar_state="collapsed"  # 사이드바 기본 접기
)

# ✅ DB 연결 함수
def get_connection():
    return pymysql.connect(
        host="article-newstocker.czyc2i0qmsx7.ap-northeast-2.rds.amazonaws.com",
        user="admin",
        password="password",
        db="an",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )

# ✅ 세션 상태 초기화
if "page" not in st.session_state:
    st.session_state.page = "login"

# ✅ 페이지 이동 함수
def go_to_signup():
    st.session_state.page = "signup"

def go_to_login():
    st.session_state.page = "login"

# ✅ 로그인 페이지
if st.session_state.page == "login":
    col1, col2 = st.columns([8, 1])
    with col2:
        st.button("회원가입", on_click=go_to_signup)

    st.markdown("## 로그인")

    username = st.text_input("아이디 (최대 10자)", max_chars=10)
    password = st.text_input("비밀번호 (최대 10자)", max_chars=10, type="password")

    if st.button("로그인"):
        if not username or not password:
            st.warning("아이디와 비밀번호를 모두 입력해주세요.")
        else:
            try:
                conn = get_connection()
                with conn.cursor() as cursor:
                    cursor.execute(
                        "SELECT * FROM user WHERE username=%s AND password=%s",
                        (username, password)
                    )
                    user = cursor.fetchone()
                conn.close()

                if user:
                    st.success(f"{username}님, 로그인 성공!")
                else:
                    st.error("아이디 또는 비밀번호가 올바르지 않습니다.")
            except Exception as e:
                st.error(f"데이터베이스 연결 오류: {e}")

# ✅ 회원가입 페이지
elif st.session_state.page == "signup":
    col1, col2 = st.columns([8, 1])
    with col2:
        st.button("로그인으로 돌아가기", on_click=go_to_login)

    st.markdown("## 회원가입")

    new_username = st.text_input("아이디 (최대 10자)", max_chars=10)
    new_password = st.text_input("비밀번호 (최대 10자)", max_chars=10, type="password")
    confirm_password = st.text_input("비밀번호 확인", max_chars=10, type="password")

    if st.button("회원가입"):
        if not new_username or not new_password or not confirm_password:
            st.warning("모든 필드를 입력해주세요.")
        elif new_password != confirm_password:
            st.error("비밀번호가 일치하지 않습니다.")
        else:
            try:
                conn = get_connection()
                with conn.cursor() as cursor:
                    cursor.execute("SELECT * FROM user WHERE username=%s", (new_username,))
                    existing_user = cursor.fetchone()

                    if existing_user:
                        st.error("이미 존재하는 아이디입니다.")
                    else:
                        cursor.execute(
                            "INSERT INTO user (username, password) VALUES (%s, %s)",
                            (new_username, new_password)
                        )
                        conn.commit()
                        st.success(f"{new_username}님, 회원가입이 완료되었습니다!")
                conn.close()
            except Exception as e:
                st.error(f"데이터베이스 오류: {e}")
