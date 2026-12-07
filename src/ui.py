import datetime
from typing import Literal

import streamlit as st

from .data import DATA_LANTAI, JADWAL, LIFTS
from .engine import Engine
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

    waktu = st.selectbox(
        S.SELECTBOX_JADWAL,
        JADWAL,
        format_func=lambda item: f"{item.start_time:%H:%M} - {item.desc}",
    )

    col1, col2 = st.columns(2)

    with col1:
        lift = st.radio(
            S.RADIO_LIFT,
            LIFTS,
            format_func=lambda item: f"{item.name} - {item.location}",
        )

    with col2:
        lantai_asal = st.selectbox(
            S.SELECTBOX_LANTAI_FROM,
            DATA_LANTAI,
            format_func=lambda item: item.name,
        )
        lantai_tujuan = st.selectbox(
            S.SELECTBOX_LANTAI_TO,
            DATA_LANTAI,
            format_func=lambda item: item.name,
        )

    st.divider()

    engine = Engine(waktu=waktu, lantai=DATA_LANTAI, lifts=LIFTS)

    saran = engine.beri_saran(
        lift=lift,
        f=lantai_asal,
        t=lantai_tujuan,
    )
    color = "gray"
    if saran.jenis == "lift":
        color = "green"
    if saran.jenis == "tangga":
        color = "yellow"
    if saran.jenis == "lift_tidak_tersedia":
        color = "red"

    st.badge(saran.pesan, color=color)
    # st.write()
    st.caption(saran.detail)
