TYPE_NAME_MAP = {
    list: "List",
    tuple: "Tuple",
    set: "Set",
    dict: "Dict",
}


def all_thing_is_obj(obj: any) -> int:
    obj_type = type(obj)

    if obj_type == str:
        print(f"{obj} is in the kitchen : {obj_type}")

    elif obj_type in TYPE_NAME_MAP:
        print(f"{TYPE_NAME_MAP[obj_type]} : {obj_type}")

    else:
        print("Type not found")

    return 42
