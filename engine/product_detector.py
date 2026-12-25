import yaml


with open(
    "config/products.yaml",
    "r",
    encoding="utf-8"
) as f:

    DATA = yaml.safe_load(f)


PRODUCTS = []

for category, values in DATA["products"].items():

    for product in values:

        PRODUCTS.append(
            product.lower()
        )

PRODUCTS = sorted(
    PRODUCTS,
    key=len,
    reverse=True
)


def detect_product(text):

    text = str(text).lower()

    for product in PRODUCTS:

        if product in text:

            return product

    # Extra product aliases

    if "adobe reader" in text:
        return "adobe"

    if "splunk universal forwarder" in text:
        return "splunk"

    return "unknown"