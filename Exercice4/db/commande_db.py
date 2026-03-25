commandes_db = [
    {
        "order_id": "550e8400-e29b-41d4-a716-446655440000",  # ✅
        "customer_email": "alice@example.com",
        "items": [
            {"product_id": 1, "quantity": 1, "price": 999.99},
            {"product_id": 2, "quantity": 2, "price": 19.99},
        ],
        "total": 1039.97
    },
    {
        "order_id": "661f9511-f30c-52e5-b827-557766551111",  # ✅
        "customer_email": "bob@example.com",
        "items": [
            {"product_id": 3, "quantity": 1, "price": 49.99},
            {"product_id": 5, "quantity": 1, "price": 79.99},
        ],
        "total": 129.98
    },
    {
        "order_id": "772a0622-a41d-63f6-c938-668877662222",  # ✅ g → a
        "customer_email": "carol@example.com",
        "items": [
            {"product_id": 4, "quantity": 2, "price": 299.99},
        ],
        "total": 599.98
    },
]
