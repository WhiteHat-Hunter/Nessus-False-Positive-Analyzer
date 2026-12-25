def ssl_rule(name):

    name = str(name).lower()

    if "ssl self-signed certificate" in name:
        return (
            True,
            "False Positive"
        )

    if "ssl certificate cannot be trusted" in name:
        return (
            True,
            "False Positive"
        )

    return (
        False,
        None
    )