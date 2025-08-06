def NULL_not_found(obj: any) -> int:
    obj_type = type(obj)

    if obj is None:
        print(f"Nothing: {obj} {obj_type}")
    elif isinstance(obj, float) and obj != obj:
        print(f"Cheese: {obj} {obj_type}")
    elif isinstance(obj, bool) and obj is False:
        print(f"Fake: {obj} {obj_type}")
    elif isinstance(obj, int) and obj == 0:
        print(f"Zero: {obj} {obj_type}")
    elif isinstance(obj, str) and len(obj) == 0:
        print(f"Empty: {obj_type}")
    else:
        print("Type not Found")
        return 1

    return 0
