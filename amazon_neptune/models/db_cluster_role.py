from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterRole(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that is associated with the DB cluster."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Describes the state of association between the IAM role and the DB cluster. The Status property returns one of
    the following values: ACTIVE - the IAM role ARN is associated with the DB cluster and can be used to access other
    Amazon services on your behalf. PENDING - the IAM role ARN is being associated with the DB cluster. INVALID - the
    IAM role ARN is associated with the DB cluster, but the DB cluster is unable to assume the IAM role in order to
    access other Amazon services on your behalf."""

    feature_name: Optional[str] = Field(default=UNSET, alias="FeatureName")
    """The name of the feature associated with the Amazon Identity and Access Management (IAM) role. For the list of
    supported feature names, see DescribeDBEngineVersions."""


class DbClusterRoleDict(TypedDict):
    role_arn: NotRequired[str]
    status: NotRequired[str]
    feature_name: NotRequired[str]
