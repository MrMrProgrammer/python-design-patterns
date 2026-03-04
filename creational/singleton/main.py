class SingletonClass:
    _instance = None

    def __init__(self):
        print("__init__ method has been called")

    def __new__(cls, *args, **kwargs):
        if not SingletonClass._instance:
            SingletonClass._instance = super(SingletonClass, cls).__new__(cls)
        return SingletonClass._instance
    
instance_1 = SingletonClass()
instance_2 = SingletonClass()
instance_3 = SingletonClass()

print(id(instance_1))
print(id(instance_2))
print(id(instance_3))
