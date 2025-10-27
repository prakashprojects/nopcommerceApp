import configparser

config = configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class ReadConfig:
    @staticmethod
    def get_login_url():
        url = config.get('login info','login_url')
        return url

    @staticmethod
    def get_username():
        username = config.get('login info', 'username')
        return username

    @staticmethod
    def get_password():
        password = config.get('login info', 'password')
        return password

    @staticmethod
    def get_invalid_username():
        invalid_username = config.get('login info', 'invalid_username')
        return invalid_username
