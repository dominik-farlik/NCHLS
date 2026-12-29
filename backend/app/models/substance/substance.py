from typing import TYPE_CHECKING, Optional

from sqlalchemy import (
    Boolean,
    ForeignKeyConstraint,
    Identity,
    Index,
    Integer,
    PrimaryKeyConstraint,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.company import Company
    from app.models.department_substance import DepartmentSubstance
    from app.models.substance.hazard_category import HazardCategory
    from app.models.substance.physical_form import PhysicalForm
    from app.models.substance.property import Property
    from app.models.substance.unit import Unit


class Substance(Base):
    __tablename__ = "substance"
    __table_args__ = (
        ForeignKeyConstraint(["company_id"], ["company.id"], name="substance_company_id_fk"),
        ForeignKeyConstraint(
            ["physical_form"], ["physical_form.name"], name="substance_physical_form_name_fk"
        ),
        ForeignKeyConstraint(["unit"], ["unit.name"], name="substance_unit_name_fk"),
        PrimaryKeyConstraint("id", name="substance_pk"),
        UniqueConstraint("code", name="substance_code_u"),
        UniqueConstraint("name", name="substance_name_u"),
        Index(
            "substance_company_code_idx",
            "company_id",
            "code",
            postgresql_where="((code IS NOT NULL) AND (company_id IS NOT NULL))",
            unique=True,
        ),
        Index(
            "substance_company_name_idx",
            "company_id",
            "name",
            postgresql_where="(company_id IS NOT NULL)",
            unique=True,
        ),
        Index(
            "substance_global_code_idx",
            "code",
            postgresql_where="((code IS NOT NULL) AND (company_id IS NULL))",
            unique=True,
        ),
        Index(
            "substance_global_name_idx",
            "name",
            postgresql_where="(company_id IS NULL)",
            unique=True,
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        Identity(start=1, increment=1, minvalue=1, maxvalue=2147483647, cycle=False, cache=1),
        primary_key=True,
        autoincrement=True,
    )
    name: Mapped[str] = mapped_column(String, nullable=False, comment="Název látky nebo směsi")
    mixture: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("true"),
        comment="Identifikuje zda se jedná o látku nebo směs",
    )
    physical_form_name: Mapped[str | None] = mapped_column(
        "physical_form", String(50), comment="Fyzikální forma (pevná, kapalná, plynná)"
    )
    unit_name: Mapped[str | None] = mapped_column(
        "unit", String(10), comment="Jednotka (g, kg, ml, l)"
    )
    sds_revision_year: Mapped[int | None] = mapped_column(
        Integer, comment="Rok revize bezpečnostního listu"
    )
    note: Mapped[str | None] = mapped_column(
        Text, comment="Dodatečná informace o látce, např. desinfekce, IPLP, analyz."
    )
    water_toxicity_ec50: Mapped[str | None] = mapped_column(
        String, comment="Koncentrace při 50% úmrtí testovaných jedinců"
    )
    manufacturer: Mapped[str | None] = mapped_column(String, comment="Výrobce látky nebo směsi")
    code: Mapped[str | None] = mapped_column(
        String(50), comment="Kód látky (pro OKL, nejspíš bude odstraněno)"
    )
    company_id: Mapped[int | None] = mapped_column(Integer)
    sds: Mapped[str | None] = mapped_column(String, comment="Cesta k souboru SDS na serveru")

    releases_chlorine: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("false"),
        comment="Uvolňuje chlor při styku s jinou látkou, musí být skladována samostatně",
    )

    hazard_category: Mapped[list["HazardCategory"]] = relationship(
        "HazardCategory", secondary="substance_hazard_category", back_populates="substance"
    )
    properties: Mapped[list["Property"]] = relationship(
        "Property", secondary="substance_property", back_populates="substance"
    )
    company: Mapped[Optional["Company"]] = relationship("Company", back_populates="substance")
    physical_form: Mapped[Optional["PhysicalForm"]] = relationship(
        "PhysicalForm", back_populates="substance"
    )
    unit: Mapped[Optional["Unit"]] = relationship("Unit", back_populates="substance")
    departments: Mapped[list["DepartmentSubstance"]] = relationship(
        "DepartmentSubstance", back_populates="substance"
    )
