from copy import deepcopy
from typing import Any


class PrototypeClass:
    def before_clone(self, obj: Any, *args, **kwargs):
        print("before clone")
        return obj

    def make_clone_obj(self, obj: Any, *args, **kwargs):
        print("make clone obj")
        return deepcopy(obj)

    def after_clone(self, obj: Any, *args, **kwargs):
        print("after clone")
        return obj

    def clone(self, *args, **kwargs) -> Any:
        obj = self.before_clone(self, *args, **kwargs)
        clone_obj = self.make_clone_obj(obj, *args, **kwargs)
        final_obj = self.after_clone(clone_obj, *args, **kwargs)
        return final_obj


class MyData(PrototypeClass):
    def __init__(self, name: str, value: str) -> None:
        self.name = name
        self.value = value

    def after_clone(self, obj: Any, *args, **kwargs):
        for key, value in kwargs.items():
            if hasattr(obj, key):
                setattr(obj, key, value)

        return obj


data_1 = MyData(name="name1", value="value1")
data_2 = data_1.clone(
    name="name2"
)

print(f"data_1.name = {data_1.name}")
print(f"data_2.name = {data_2.name}")
