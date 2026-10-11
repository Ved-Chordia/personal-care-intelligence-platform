from extensions import db
from models.user import utc_now
from sqlalchemy.dialects.mysql import BIGINT
from sqlalchemy.dialects.mysql import TINYINT

class UserProfile(db.Model):
    __tablename__ = "user_profiles"

    user_id = db.Column(
        BIGINT(unsigned=True),
        db.ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )

    age = db.Column(TINYINT(unsigned=True), nullable=True)
    skin_type = db.Column(db.String(40), nullable=True)
    hair_type = db.Column(db.String(40), nullable=True)
    scalp_type = db.Column(db.String(40), nullable=True)
    state_code = db.Column(db.String(2), nullable=True)

    budget_amount = db.Column(
        db.Numeric(10, 2),
        nullable=False,
        default=0,
    )
    budget_currency = db.Column(
        db.String(3),
        nullable=False,
        default="INR",
    )

    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=utc_now,
        onupdate=utc_now,
    )

    user = db.relationship("User", back_populates="profile")

    def __repr__(self):
        return f"<UserProfile user_id={self.user_id}>"