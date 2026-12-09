from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subject_structure import SubjectStructure, SubjectStructureDict


class RdfGraphSummary(SdkBaseModel):
    num_distinct_subjects: Optional[int] = Field(default=UNSET, alias="numDistinctSubjects")
    """The number of distinct subjects in the graph."""

    num_distinct_predicates: Optional[int] = Field(default=UNSET, alias="numDistinctPredicates")
    """The number of distinct predicates in the graph."""

    num_quads: Optional[int] = Field(default=UNSET, alias="numQuads")
    """The number of quads in the graph."""

    num_classes: Optional[int] = Field(default=UNSET, alias="numClasses")
    """The number of classes in the graph."""

    classes: Optional[list[str]] = UNSET
    """A list of the classes in the graph."""

    predicates: Optional[list[int]] = UNSET
    """"A list of predicates in the graph, along with the predicate counts."""

    subject_structures: Optional[list[SubjectStructure]] = Field(default=UNSET, alias="subjectStructures")
    """This field is only present when the request mode is DETAILED. It contains a list of subject structures."""


class RdfGraphSummaryDict(TypedDict):
    num_distinct_subjects: NotRequired[int]
    num_distinct_predicates: NotRequired[int]
    num_quads: NotRequired[int]
    num_classes: NotRequired[int]
    classes: NotRequired[list[str]]
    predicates: NotRequired[list[int]]
    subject_structures: NotRequired[list[SubjectStructureDict]]
