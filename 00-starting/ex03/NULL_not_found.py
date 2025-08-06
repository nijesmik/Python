TYPE_NAME_MAP = {float: "Cheese", int: "Zero", bool: "Fake"}


def NULL_not_found(obj: any) -> int:
    if obj:
        print("Type not Found")
        return 1

    obj_type = type(obj)

    if obj_type == str:
        print(f"Empty: {obj_type}")

    elif obj is None:
        print(f"Nothing: {obj} {obj_type}")

    else:
        print(f"{TYPE_NAME_MAP[obj_type]}: {obj} {obj_type}")

    return 0
