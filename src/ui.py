import datetime
import enum

import streamlit as st

from .strings import STRINGS as S


class PRESET_JADWAL(enum.Enum):
    PAGI = datetime.time(7, 0, 0)
    SIANG = datetime.time(12, 0, 0)
    SORE = datetime.time(15, 0, 0)


def run_ui() -> None:
    st.set_page_config(page_title=S.TAB_TITLE)

    if "slider_jadwal" not in st.session_state:
        st.session_state.slider_jadwal = st.session_state.selectbox_jadwal
    if "selectbox_jadwal" not in st.session_state:
        st.session_state.selectbox_jadwal = PRESET_JADWAL.PAGI.value

    def sync_jadwal() -> None:
        st.session_state.slider_jadwal = st.session_state.selectbox_jadwal

    st.title(S.TITLE)
    st.text(S.DESCRIPTION)
    #st.set_page_config(page_title=S.TAB_TITLE)

    col1, col2 = st.columns(2)

    with col1:
        SLIDER_JADWAL = st.slider(
            S.SLIDER_JADWAL,
            min_value=datetime.time(0, 0, 0),
            max_value=datetime.time(23, 59, 59),
            key="slider_jadwal",
        )

    with col2:
        SELECTBOX_JADWAL = st.selectbox(
            S.SELECTBOX_JADWAL,
            [PRESET_JADWAL.PAGI.value, PRESET_JADWAL.SIANG.value, PRESET_JADWAL.SORE.value],
            key="selectbox_jadwal",
            on_change=sync_jadwal,
        )
