from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class VehicleRegistrationMaster(Base):
    __tablename__ = "vehicle_registration_master"

    id = Column(Integer, primary_key=True)

    lic_number = Column(String)
    vin = Column(String)
    registered_owner = Column(String)
    cls = Column(String)
    unladen_weight = Column(String)
    make = Column(String)
    yr_mdl = Column(String)
    yr_sold = Column(String)
    body_type_model = Column(String)
    type_license = Column(String)
    type_vehicle = Column(String)

    expiration_date = Column(Date)
    date_issued = Column(Date)
    date_received = Column(Date)

    amount_paid = Column(String)
    use_tax = Column(String)
    sticker_issued = Column(String)
    certs_typed = Column(String)

    mp = Column(String)
    mo = Column(String)
    axl = Column(String)
    wc = Column(String)
    cc_alco = Column(String)
    type_vehicle_use = Column(String)

    undercover = relationship(
        "VehicleRegistrationUndercover",
        back_populates="master",
        cascade="all, delete-orphan"
    )

    fictitious = relationship(
        "VehicleRegistrationFictitious",
        back_populates="master",
        cascade="all, delete-orphan"
    )

    reciprocal_received = relationship(
        "VehicleRegistrationReciprocalReceived",
        back_populates="master",
        cascade="all, delete-orphan"
    )


class VehicleRegistrationUndercover(Base):
    __tablename__ = "vehicle_registration_undercover"

    id = Column(Integer, primary_key=True)

    lic_number = Column(String)
    vin = Column(String)
    registered_owner = Column(String)
    make = Column(String)
    yr_mdl = Column(String)
    yr_sold = Column(String)
    cls = Column(String)
    type_license = Column(String)
    body_type_model = Column(String)
    type_vehicle = Column(String)

    mp = Column(String)
    mo = Column(String)
    axl = Column(String)
    wc = Column(String)
    unladen_weight = Column(String)
    certs_typed = Column(String)

    expiration_date = Column(Date)
    date_issued = Column(Date)
    date_received = Column(Date)
    amount_paid = Column(String)
    use_tax = Column(String)
    sticker_issued = Column(String)

    master_id = Column(Integer, ForeignKey("vehicle_registration_master.id"))
    master = relationship("VehicleRegistrationMaster", back_populates="undercover")


class VehicleRegistrationFictitious(Base):
    __tablename__ = "vehicle_registration_fictitious"

    id = Column(Integer, primary_key=True)

    lic_number = Column(String)
    vin = Column(String)
    registered_owner = Column(String)
    make = Column(String)
    yr_mdl = Column(String)
    yr_sold = Column(String)

    type_license = Column(String)
    type_vehicle = Column(String)
    date_issued = Column(Date)
    expiration_date = Column(Date)

    amount_paid = Column(String)
    use_tax = Column(String)
    sticker_issued = Column(String)

    mp = Column(String)
    mo = Column(String)
    axl = Column(String)
    wc = Column(String)
    unladen_weight = Column(String)
    certs_typed = Column(String)
    year = Column(String)
    document_type = Column(String)
    lien_holder = Column(String)
    pic = Column(String)



    master_id = Column(Integer, ForeignKey("vehicle_registration_master.id"))
    master = relationship("VehicleRegistrationMaster", back_populates="fictitious")


class VehicleRegistrationReciprocalReceived(Base):
    __tablename__ = "vehicle_registration_reciprocal_received"

    id = Column(Integer, primary_key=True)

    registered_owner = Column(String)
    expiration_date = Column(Date)
    date_received = Column(Date)

    master_id = Column(Integer, ForeignKey("vehicle_registration_master.id"))
    master = relationship(
        "VehicleRegistrationMaster",
        back_populates="reciprocal_received"
    )
