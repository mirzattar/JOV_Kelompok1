import datetime
from typing import Literal

import streamlit as st

from .data import DATA_LANTAI, JADWAL, LIFT_INFO
from .strings import STRINGS as S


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

    st.title(S.TITLE)
    st.text(S.DESCRIPTION)

    if 'selected_jadwal' not in st.session_state:
        st.session_state.selected_jadwal = JADWAL.MASUK_KELAS.value.start_time

    def jadwal_state() -> None:
        st.session_state.selected_jadwal = SELECTBOX_JADWAL

    SELECTBOX_JADWAL = st.selectbox(S.SELECTBOX_JADWAL, [x.value.start_time for x in JADWAL], on_change=jadwal_state)

    col1, col2 = st.columns(2)

    with col1:
        st.radio(S.RADIO_LIFT, [f"{x} - {LIFT_INFO[x]['lokasi']}" for x in LIFT_INFO])

    with col2:
        lantai_asal = st.selectbox(S.SELECTBOX_LANTAI_FROM, [x for x in DATA_LANTAI], key=0)
        lantai_tujuan = st.selectbox(S.SELECTBOX_LANTAI_TO, [x for x in DATA_LANTAI], key=1)
