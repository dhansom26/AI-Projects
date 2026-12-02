
from pydantic import BaseModel, Field
from typing import List


class FunctionalRequirement(BaseModel):
    requirement_id: str
    description: str
    priority: str
    source_text: str


class NonFunctionalRequirement(BaseModel):
    requirement_id: str
    category: str
    description: str
    source_text: str


class BRDAnalysis(BaseModel):
    business_objective: str

    in_scope: List[str] = Field(default_factory=list)
    out_of_scope: List[str] = Field(default_factory=list)

    functional_requirements: List[FunctionalRequirement] = Field(
        default_factory=list
    )

    non_functional_requirements: List[NonFunctionalRequirement] = Field(
        default_factory=list
    )

    assumptions: List[str] = Field(default_factory=list) #default list of string initaited
    ambiguities: List[str] = Field(default_factory=list)
    contradictions: List[str] = Field(default_factory=list)

    missing_information: List[str] = Field(default_factory=list)
