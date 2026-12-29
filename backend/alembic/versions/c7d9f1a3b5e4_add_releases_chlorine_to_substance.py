"""add releases_chlorine attribute to table substance

Revision ID: c7d9f1a3b5e4
Revises: a3c5e7f9b1d2
Create Date: 2026-12-29 12:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "c7d9f1a3b5e4"
down_revision: str | Sequence[str] | None = "a3c5e7f9b1d2"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "substance",
        sa.Column(
            "releases_chlorine",
            sa.Boolean(),
            server_default=sa.text("false"),
            nullable=False,
            comment="Uvolňuje chlor při styku s jinou látkou, musí být skladována samostatně",
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("substance", "releases_chlorine")
