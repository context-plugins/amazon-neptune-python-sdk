from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet import Subnet, SubnetDict


class DbSubnetGroup(SdkBaseModel):
    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    """The name of the DB subnet group."""

    db_subnet_group_description: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupDescription")
    """Provides the description of the DB subnet group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Provides the VpcId of the DB subnet group."""

    subnet_group_status: Optional[str] = Field(default=UNSET, alias="SubnetGroupStatus")
    """Provides the status of the DB subnet group."""

    subnets: Optional[list[Subnet]] = Field(default=UNSET, alias="Subnets")
    """Contains a list of Subnet elements."""

    db_subnet_group_arn: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupArn")
    """The Amazon Resource Name (ARN) for the DB subnet group."""

    supported_network_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedNetworkTypes")
    """The network types supported by the DB subnet group. Valid network types include IPV4 and DUAL. A DB subnet group
    supports DUAL if all subnets in the group have both IPv4 and IPv6 CIDRs."""


class DbSubnetGroupDict(TypedDict):
    db_subnet_group_name: NotRequired[str]
    db_subnet_group_description: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_group_status: NotRequired[str]
    subnets: NotRequired[list[SubnetDict]]
    db_subnet_group_arn: NotRequired[str]
    supported_network_types: NotRequired[list[str]]
