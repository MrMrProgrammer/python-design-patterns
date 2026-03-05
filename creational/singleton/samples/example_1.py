class ConfigurationClass:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(
                ConfigurationClass,
                cls
            ).__new__(cls, *args, **kwargs)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        print("Configuration has been loaded !!!")
        self.settings = {
            "database_engine": "mysql",
            "database_host": "localhost",
            "database_port": "2701"
        }
    
    def get_setting(self, key):
        return self.settings.get(key, None)
    

config_1 = ConfigurationClass()
config_2 = ConfigurationClass()

print(config_1.get_setting("database_engine"))
print(config_2.get_setting("database_host"))

print(f"config_1 is config_2: {config_1 is config_2}")
