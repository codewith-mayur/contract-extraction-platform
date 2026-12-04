from pydantic import BaseModel, Field
from typing import List, Optional


class Rate(BaseModel):

    effective_from_date: Optional[str] = None
    effective_to_date: Optional[str] = None

    reimbursement_amt: Optional[str] = None

    reimbursement_rate: Optional[str] = None

    reimbursement_methodology: Optional[str] = None

    method_of_payment: Optional[str] = None


class Code(BaseModel):

    code_type: Optional[str] = None

    code: Optional[str] = None

    effective_from_date: Optional[str] = None

    effective_to_date: Optional[str] = None


class Service(BaseModel):

    service_type: Optional[str] = None

    service_name: Optional[str] = None

    revenue_cd_ind: Optional[str] = None

    drg_cd_ind: Optional[str] = None

    cpt_ind: Optional[str] = None

    hcpcs_ind: Optional[str] = None

    codes: List[Code] = Field(
        default_factory=list
    )

    rates: List[Rate] = Field(
        default_factory=list
    )


class Provider(BaseModel):

    provider_name: Optional[str] = None

    tax_id: Optional[str] = None

    effective_from_date: Optional[str] = None

    effective_to_date: Optional[str] = None

    services: List[Service] = Field(
        default_factory=list
    )


class Contract(BaseModel):

    contract_name: Optional[str] = None

    lob_ind: Optional[str] = None

    effective_from_date: Optional[str] = None

    effective_to_date: Optional[str] = None

    providers: List[Provider] = Field(
        default_factory=list
    )