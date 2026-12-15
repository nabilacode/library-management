class Admin:
    def __init__(self, username, password):
        self.__username = username
        self.__password = password

    def get_username(self):
        return self.__username

    def validasi_login(self, username, password):
        return self.__username == username and self.__password == password
