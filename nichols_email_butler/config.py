class Config:
    def __init__(self, path: str = "config.toml"):
        import tomllib

        with open(path, "rb") as f:
            self.config = tomllib.load(f)

    def __getitem__(self, key):
        value = self.config
        for key in key.split("."):
            value = value[key]
        return value