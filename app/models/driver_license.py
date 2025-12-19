from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class DriverLicense(Base):
    __tablename__ = "driver_license"

    id = Column(Integer, primary_key=True)

    tln = Column(String)
    tfn = Column(String)
    tdl = Column(String)
    fdl = Column(String)
    fln = Column(String)
    ffn = Column(String)
    agency = Column(String)
    date_issued = Column(Date)

    contact = relationship(
        "DriverLicenseContact",
        back_populates="driver_license",
        uselist=False,
        cascade="all, delete-orphan"
    )


class DriverLicenseContact(Base):
    __tablename__ = "driver_license_contact"

    id = Column(Integer, primary_key=True)
    contact = Column(String)

    driver_license_id = Column(
        Integer,
        ForeignKey("driver_license.id", ondelete="CASCADE")
    )

    driver_license = relationship("DriverLicense", back_populates="contact")
