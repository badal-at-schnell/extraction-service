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
    expiration_date = Column(Date)
    contact = Column(String)
    address = Column(String)
    approval_status = Column(String)
    original_record_id = Column(Integer)
    # document_type = Column(String)
    # tracking_number = Column(String)
    # current_date = Column(Date)
    # expired = Column(String)
    # date_issued = Column(Date)
    # date = Column(Date)
    # exp_date = Column(Date)
    # tech_id = Column(String)
    # ssn = Column(String)
    # license_number = Column(String)
    # class1 = Column(String)
    # class2 = Column(String)
    # restr = Column(String)
    # comment1 = Column(String)
    # comment2 = Column(String)
    # name_line1 = Column(String)
    # name_line2 = Column(String)
    # endorse = Column(String)
    # city = Column(String)
    # state = Column(String)
    # zip = Column(String)
    # captured_office_id = Column(String)
    # sex = Column(String)
    # eyes = Column(String)
    # hair = Column(String)
    # application_office_id = Column(String)
    # height_ft = Column(String)
    # height_in = Column(String)
    # weight = Column(String)
    # emp_id = Column(String)
    # dob = Column(Date)
    # issue_date = Column(Date)
    # expires = Column(Date)
    # photo_date = Column(Date)
    # application_date = Column(Date)
    # fee_due_year = Column(Date)
    # lreid = Column(String)
    # photo_office = Column(String)
    # cashier_sequence_number = Column(String)
    # photo_required = Column(Boolean)
    # fingerprint_required = Column(Boolean)
    # donor_indicator = Column(Boolean)
    # fed_limits_apply = Column(Boolean)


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
