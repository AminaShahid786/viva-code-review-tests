"""Build lines for a sales report."""


def sale_line(item, price):
    """One line of the report."""
    return "%s costs %s" % (item, price)


def header():
    """First line of the report."""
    return f"SALES REPORT"
