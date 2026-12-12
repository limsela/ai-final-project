# -*- coding: utf-8 -*-
"""main.py 의 정제() 와 읽기() 가 고친 대로 동작하는지 지키는 테스트.

실행:  pytest -v
"""
import pytest

import config
from main import 읽기, 정제

설정 = config.DOMAINS["가계부"]   # 사용할_도메인 을 바꿔도 테스트는 가계부 기준으로 돈다


def 행(금액, 항목="식비"):
    """테스트용 가계부 행 하나를 만든다."""
    return {"날짜": "2026-03-02", "항목": 항목, "금액": 금액}


def test_정상_행은_그대로_남는다():
    남김, 버림 = 정제([행("17013", "통신")], 설정)
    assert 남김 == [("2026-03-02", "통신", 17013)]
    assert sum(버림.values()) == 0


def test_금액이_비어_있으면_버린다():
    남김, 버림 = 정제([행(""), 행("   ")], 설정)
    assert 남김 == []
    assert 버림["수치가 비어 있음"] == 2


@pytest.mark.parametrize("금액, 남는가", [
    ("0", True), ("99999", True), ("100000", True),
    ("100001", False), ("-1", False),
])
def test_경계값_최댓값_100000원은_남는다(금액, 남는가):
    남김, 버림 = 정제([행(금액)], 설정)
    assert (len(남김) == 1) == 남는가


def test_천_단위_쉼표가_있어도_숫자로_읽는다():
    남김, 버림 = 정제([행("35,366"), 행("1,793")], 설정)
    assert [값 for 날짜, 분류, 값 in 남김] == [35366, 1793]
    assert 버림["숫자가 아님"] == 0


def test_없는_파일이면_조용히_넘어가지_않고_멈춘다():
    with pytest.raises(FileNotFoundError):
        읽기("data/없는파일.csv")
