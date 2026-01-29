import datetime
from typing import List, Optional
from datetime import datetime
from sqlalchemy import ForeignKey, String, JSON, DateTime
from sqlalchemy.dialects.postrgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass

class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    internal_code: Mapped[str] = mapped_column(String(50), unique=True) # examples: ey, ibm, capgemini etc.
    configs: Mapped[List["SearchConfig"]] = relationship(back_populates="company")

class SearchConfig(Base):
    __tablename__ = "search_configs"

    id: Mapped[int] = mapped_column(primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.id"))
    endpoint_path: Mapped[str] = mapped_column(String(255))  # ex. /wp-json/macs/v1/jobs
    query_params: Mapped[dict] = mapped_column(JSONB)
    company: Mapped["Company"] = relationship(back_populates="configs")


class ProcessedJobs(Base):
    __tablename__ = "processed_jobs"
    id: Mapped[int] = mapped_column(primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.id"))
    external_id: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(150))
    location: Mapped[Optional[str]] = mapped_column(String(100))
    found_at = Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    company: Mapped["Company"] = relationship()