from smart_config import ConfigLoader

class Utility:
    environments = {}

    @staticmethod
    def load_environments():
        Utility.environments = ConfigLoader("config.yml").get_config()