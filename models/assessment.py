from datetime import datetime, timezone

from sqlalchemy.dialects.mysql import BIGINT, JSON, DATETIME
from extensions import db


def utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Assessment(db.Model):
    __tablename__ = "assessments"

    id = db.Column(
        BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )

    user_id = db.Column(
        BIGINT(unsigned=True),
        db.ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
    )

    domain = db.Column(db.String(20), nullable=False)
    answers_json = db.Column(JSON, nullable=False)
    summary = db.Column(db.Text, nullable=True)
    created_at = db.Column(
        DATETIME(fsp=6),
        nullable=False,
        default=utc_now,
    )

    __table_args__ = (
        db.Index("ix_assessments_user_created", "user_id", "created_at"),
        db.Index(
            "ix_assessments_user_domain_created",
            "user_id",
            "domain",
            "created_at",
        ),
        db.CheckConstraint(
            "domain IN ('skin', 'hair', 'scalp')",
            name="ck_assessments_domain",
        ),
    )

    user = db.relationship("User", backref="assessments")

    concerns = db.relationship(
        "AssessmentConcern",
        back_populates="assessment",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    def __repr__(self):
        return f"<Assessment id={self.id} user_id={self.user_id} domain={self.domain!r}>"