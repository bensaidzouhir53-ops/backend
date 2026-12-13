"""Product catalog — single source of truth for names, SKUs, and validation."""

PRODUCT_CATALOG: dict[str, dict[str, str]] = {
    "herbal-lung-spray": {
        "name_ar": "بخاخ تنظيف الرئتين العشبي لتنفس مريح",
        "sku": "HBLEANSPRY44",
    },
    "molien-drops": {
        "name_ar": "كحة، بلغم، وكتمة؟ قطرات مستخلص المولين تنظّف رئتك من جوّا وتطرد بلغم السنين!",
        "sku": "MOILZOUH",
    },
    "breathdetox-mullein": {
        "name_ar": "كحة، بلغم، وكتمة؟ قطرات مستخلص المولين تنظّف رئتك من جوّا وتطرد بلغم السنين!",
        "sku": "MOILZOUH",
    },
    "cigarette-filter": {
        "name_ar": "منفضة سجائر للسيارة تجمع الرماد وتخلي سيارتك أرتب",
        "sku": "MP-W2CMQSXZ2WDU",
    },
    "deos-supplement": {
        "name_ar": "ودّع ريحة الفم والجسم المزعجة — وخلّك منعش من الداخل",
        "sku": "MP-00AWZXCCEMLS",
    },
    "mystery-gift-box": {
        "name_ar": "صندوق هدية غامض مجاني مع الطلب",
        "sku": "MP-F9NVH6XPZM8G",
    },
}

VALID_PRODUCTS = set(PRODUCT_CATALOG.keys())

PRODUCT_NAMES_AR = {slug: data["name_ar"] for slug, data in PRODUCT_CATALOG.items()}
PRODUCT_SKUS = {slug: data["sku"] for slug, data in PRODUCT_CATALOG.items()}
