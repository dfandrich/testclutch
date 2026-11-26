"""Type definitions of parsed logs."""

from collections.abc import Mapping
from dataclasses import dataclass

from testclutch.testcasedef import TestResult


@dataclass(slots=True)
class SingleTestFinding:
    """Class to hold the result of a single run of a single test."""

    name: str           # test name
    result: TestResult  # test result
    reason: str         # reason for result (if any)
    duration: int       # test duration in microseconds


TestCases = list[SingleTestFinding]
TestMetaStr = dict[str, str]  # raw data from DB
TestMeta = dict[str, str | int]  # data to be stored into DB
TestMetaIn = Mapping[str, str | int]  # data used as an input parameter & unmodified
ParsedLog = tuple[TestMeta, TestCases]
