
from alembic import op


# Revision identifiers
revision = "70e0d6e1a88a"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():

    # User table constraints
    with op.batch_alter_table("users") as batch_op:

        batch_op.create_check_constraint(
            "check_user_name",
            "length(trim(name)) > 0"
        )

        batch_op.create_check_constraint(
            "check_email_lowercase",
            "email = lower(email)"
        )

    # Transaction table constraints
    with op.batch_alter_table("transactions") as batch_op:

        batch_op.create_index(
            "ix_transactions_user_id",
            ["user_id"],
            unique=False
        )

        batch_op.create_check_constraint(
            "check_positive_amount",
            "amount > 0"
        )

        batch_op.create_check_constraint(
            "check_transaction_type",
            "type IN ('income', 'expense')"
        )

        batch_op.create_check_constraint(
            "check_transaction_title",
            "length(trim(title)) > 0"
        )


def downgrade():

    with op.batch_alter_table("transactions") as batch_op:

        batch_op.drop_constraint(
            "check_transaction_title",
            type_="check"
        )

        batch_op.drop_constraint(
            "check_transaction_type",
            type_="check"
        )

        batch_op.drop_constraint(
            "check_positive_amount",
            type_="check"
        )

        batch_op.drop_index("ix_transactions_user_id")

    with op.batch_alter_table("users") as batch_op:

        batch_op.drop_constraint(
            "check_email_lowercase",
            type_="check"
        )

        batch_op.drop_constraint(
            "check_user_name",
            type_="check"
        )
