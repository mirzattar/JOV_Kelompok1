import datetime
import enum
from typing import Literal

import streamlit as st

from .strings import STRINGS as S


class PRESET_JADWAL(enum.Enum):
    PAGI = datetime.time(7, 0, 0)
    SIANG = datetime.time(12, 0, 0)
    SORE = datetime.time(15, 0, 0)


def compare_dates(f: datetime.time, operand: Literal[">", ">=", "==", "<=", "<"], t: datetime.time) -> bool:
    match operand:
        case ">":
            return f > t
        case ">=":
            return f >= t
        case "==":
            return f == t
        case "<=":
            return f <= t
        case "<":
            return f < t


def run_ui() -> None:
    st.set_page_config(page_title=S.TAB_TITLE)

    if "slider_jadwal" not in st.session_state:
        st.session_state.slider_jadwal = PRESET_JADWAL.PAGI.value
    if "selectbox_jadwal" not in st.session_state:
        st.session_state.selectbox_jadwal = PRESET_JADWAL.PAGI.value

    def sync_selectbox_to_slider() -> None:
        st.session_state.slider_jadwal = st.session_state.selectbox_jadwal

    def sync_slider_to_selectbox() -> None:
        if compare_dates(st.session_state.slider_jadwal, ">=", PRESET_JADWAL.PAGI.value): st.session_state.selectbox_jadwal = PRESET_JADWAL.PAGI.value
        if compare_dates(st.session_state.slider_jadwal, ">=", PRESET_JADWAL.SIANG.value): st.session_state.selectbox_jadwal = PRESET_JADWAL.SIANG.value
        if compare_dates(st.session_state.slider_jadwal, ">=", PRESET_JADWAL.SORE.value): st.session_state.selectbox_jadwal = PRESET_JADWAL.SORE.value

    st.title(S.TITLE)
    st.text(S.DESCRIPTION)
    #st.set_page_config(page_title=S.TAB_TITLE)

    col1, col2 = st.columns(2)

    with col1:
        SLIDER_JADWAL = st.slider(
            S.SLIDER_JADWAL,
            min_value=datetime.time(6, 0, 0),
            max_value=datetime.time(18, 59, 59),
            key="slider_jadwal",
            on_change=sync_slider_to_selectbox
        )

    with col2:
        SELECTBOX_JADWAL = st.selectbox(
            S.SELECTBOX_JADWAL,
            [PRESET_JADWAL.PAGI.value, PRESET_JADWAL.SIANG.value, PRESET_JADWAL.SORE.value],
            key="selectbox_jadwal",
            on_change=sync_selectbox_to_slider
        )
