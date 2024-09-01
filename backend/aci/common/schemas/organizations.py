from pydantic import BaseModel, EmailStr

from aci-pilot.common.enums import OrganizationRole


class InviteMemberRequest(BaseModel):
    email: EmailStr
    role: OrganizationRole
