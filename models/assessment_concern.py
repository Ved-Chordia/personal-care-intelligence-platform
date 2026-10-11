from sqlalchemy.dialects.mysql import BIGINT, DATETIME

from extensions import db
from models.assessment import utc_now


class AssessmentConcern(db.Model):
    __tablename__ = "assessment_concerns"

    id = db.Column(
        BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )

    assessment_id = db.Column(
        BIGINT(unsigned=True),
        db.ForeignKey("assessments.id", ondelete="CASCADE"),
        nullable=False,
    )

    domain = db.Column(db.String(20), nullable=False)
    concern_code = db.Column(db.String(60), nullable=False)
    severity = db.Column(db.String(20), nullable=True)

    created_at = db.Column(
        DATETIME(fsp=6),
        nullable=False,
        default=utc_now,
    )

    __table_args__ = (
        db.Index("ix_assessment_concerns_assessment", "assessment_id"),
        db.Index(
            "ix_assessment_concerns_domain_code",
            "domain",
            "concern_code",
        ),
        db.UniqueConstraint(
            "assessment_id",
            "domain",
            "concern_code",
            name="uq_assessment_concern_tag",
        ),
        db.CheckConstraint(
            "domain IN ('skin', 'hair', 'scalp')",
            name="ck_assessment_concerns_domain",
        ),
    )

    assessment = db.relationship(
        "Assessment",
        back_populates="concerns",
    )

    def __repr__(self):
        return (
            f"<AssessmentConcern id={self.id} "
            f"assessment_id={self.assessment_id} "
            f"concern_code={self.concern_code!r}>"
        )