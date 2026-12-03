class OrderData:
    BASE_ORDER_BODY = {
        "firstName": "Наруто",
        "lastName": "Узумаки",
        "address": "Коноха, 142 апт.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-12-10",
        "comment": "Саске, вернись в Коноху"
    }

    COLOR_OPTIONS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ]

class ResponseMessages:
    COURIER_CREATED = {"ok": True}
    COURIER_ALREADY_EXISTS = "Этот логин уже используется"
    NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"
    NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
