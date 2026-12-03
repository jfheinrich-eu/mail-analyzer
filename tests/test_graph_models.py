from mail_analyzer.graph.models import (
    GraphUser,
)


def test_graph_user() -> None:

    user = GraphUser(
        display_name="John Doe",
        mail="john@example.com",
        user_principal_name="john@example.com",
    )

    assert user.display_name == "John Doe"
