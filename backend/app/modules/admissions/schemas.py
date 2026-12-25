from datetime import date
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

Text = Annotated[str, Field(min_length=1, max_length=2000)]
Name = Annotated[str, Field(min_length=1, max_length=120)]


class Data(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Named(Data):
    name: Name


class Location(Data):
    location: Literal["Casualty", "Awaiting bed", "Other ward", "Department", "Cubicle"]
    cubicle_id: UUID | None = None
    details: Name | None = None
    primary_discipline: Name

    @model_validator(mode="after")
    def validate_place(self):
        if (self.location == "Cubicle") != bool(self.cubicle_id):
            raise ValueError("Select the cubicle for an orthopaedic placement")
        if self.location in ("Other ward", "Department") and not self.details:
            raise ValueError("Specify the location")
        return self


class Plan(Data):
    reason: Literal["Treating sepsis", "Conservative management", "Surgical management", "Other"]
    other_reason: Text | None = None
    initial_management: Text | None = None
    procedure: Text | None = None
    management: Literal["Operative", "Non-operative", "Undecided"] = "Undecided"
    theatre: Literal["Yes", "No", "Undecided"] = "Undecided"
    instructions: Text | None = None
    awaiting_operation: bool = False
    proposed_date: date | None = None
    delay_reason: Text | None = None

    @model_validator(mode="after")
    def validate_plan(self):
        if self.reason == "Other" and not self.other_reason:
            raise ValueError("Provide the reason")
        if self.awaiting_operation and self.reason != "Surgical management":
            raise ValueError("Only surgical admissions may await an operation")
        if not self.awaiting_operation and (self.proposed_date or self.delay_reason):
            raise ValueError("Select awaiting operation first")
        return self


class Study(Data):
    classification: Name | None = None
    outcome: Text | None = None


class Diagnosis(Study):
    category: Literal["Fracture", "Dislocation", "Soft tissue", "Infection", "Degenerative", "Other"]
    side: Literal["Left", "Right", "Bilateral", "Not applicable", "Unknown"] = "Unknown"
    fracture_type: Literal["Open", "Closed", "Unknown"] | None = None
    bone: Name | None = None
    position: Literal["Proximal", "Shaft", "Distal"] | None = None
    gustilo: Literal["I", "II", "IIIA", "IIIB", "IIIC", "Not graded"] | None = None
    region: Name | None = None
    diagnosis: Text | None = None

    @model_validator(mode="after")
    def check_fracture(self):
        if self.category != "Fracture" and any((self.bone, self.position, self.fracture_type, self.gustilo)):
            raise ValueError("Fracture fields require a fracture diagnosis")
        if self.position and self.bone not in {"Humerus", "Radius", "Ulna", "Femur", "Tibia", "Fibula"}:
            raise ValueError("Choose a long bone before its position")
        if self.gustilo and self.fracture_type != "Open":
            raise ValueError("Gustilo applies only to open fractures")
        return self


class Admit(Data):
    started_at: AwareDatetime | None = None
    source: Literal["Casualty", "Orthopaedic OPD", "Other hospital", "Internal", "Elective"]
    department: Name | None = None
    site_id: UUID | None = None
    referring_doctor: Name | None = None
    referral_reason: Text | None = None
    injury_date: date | None = None
    mechanism: Text | None = None
    injuries: list[Diagnosis] = Field(min_length=1, max_length=50)
    plan: Plan
    placement: Location

    @model_validator(mode="after")
    def validate_source(self):
        if (self.source == "Other hospital") != bool(self.site_id):
            raise ValueError("Select an outreach site for an external referral")
        if (self.source == "Internal") != bool(self.department):
            raise ValueError("Specify the referring ward or department for an internal referral")
        return self


class Version(Data):
    version: int = Field(ge=1)


class InjuryChange(Version):
    injury: Diagnosis


class Move(Version):
    placement: Location


class ChangePlan(Version):
    plan: Plan


class Research(Version, Study):
    pass


class NewNote(Version):
    kind: Literal["Consultation", "Progress"]
    body: Text
