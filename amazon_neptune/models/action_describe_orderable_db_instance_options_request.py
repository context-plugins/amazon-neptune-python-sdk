from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeOrderableDbInstanceOptionsRequest(SdkBaseModel):
    action: Literal["DescribeOrderableDBInstanceOptions"] = Field(
        default="DescribeOrderableDBInstanceOptions", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    engine: str = Field(alias="Engine")
    """The name of the engine to retrieve DB instance options for."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version filter value. Specify this parameter to show only the available offerings matching the
    specified engine version."""

    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    """The DB instance class filter value. Specify this parameter to show only the available offerings matching the
    specified DB instance class."""

    license_model: Optional[str] = Field(default=UNSET, alias="LicenseModel")
    """The license model filter value. Specify this parameter to show only the available offerings matching the
    specified license model."""

    vpc: Optional[bool] = Field(default=UNSET, alias="Vpc")
    """The VPC filter value. Specify this parameter to show only the available VPC or non-VPC offerings."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter
    is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords ."""


class ActionDescribeOrderableDbInstanceOptionsRequestDict(TypedDict):
    action: Literal["DescribeOrderableDBInstanceOptions"]
    version: Literal["2014-10-31"]
    engine: str
    engine_version: NotRequired[str]
    db_instance_class: NotRequired[str]
    license_model: NotRequired[str]
    vpc: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
