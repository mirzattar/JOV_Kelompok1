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

    st.title(S.TITLE)
    st.text(S.DESCRIPTION)
    #st.set_page_config(page_title=S.TAB_TITLE)

    SELECTBOX_JADWAL = st.selectbox(
        S.SELECTBOX_JADWAL,
        [PRESET_JADWAL.PAGI.value, PRESET_JADWAL.SIANG.value, PRESET_JADWAL.SORE.value],
    )
