from sqlalchemy.dialects.mysql import BIGINT, DATETIME

from extensions import db
from models.user import utc_now


class Ingredient(db.Model):
    __tablename__ = "ingredients"

    id = db.Column(
        BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )

    canonical_name = db.Column(
        db.String(160),
        nullable=False,
        unique=True,
    )

    description = db.Column(db.Text, nullable=True)

    source_name = db.Column(db.String(120), nullable=True)
    source_url = db.Column(db.String(2048), nullable=True)

    review_status = db.Column(
        db.String(20),
        nullable=False,
        default="unreviewed",
    )

    created_at = db.Column(
        DATETIME(fsp=6),
        nullable=False,
        default=utc_now,
    )

    updated_at = db.Column(
        DATETIME(fsp=6),
        nullable=False,
        default=utc_now,
        onupdate=utc_now,
    )

    __table_args__ = (
        db.CheckConstraint(
            "review_status IN ('unreviewed', 'reviewed')",
            name="ck_ingredients_review_status",
        ),
    )

    def __repr__(self):
        return (
            f"<Ingredient id={self.id} "
            f"name={self.canonical_name!r}>"
        )