class Config:
    SECRET_KEY = "RANFLA_NUEVA2026"
    DEBUG = True


class DevelopmentConfig(Config):
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = 'mysql'
    MYSQL_DB = 'taller'
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_USERNAME = 'daniel.santana3465@alumnos.udg.mx'
    MAIL_PASSWORD = 'fnuroswjfjwdlkwo'
    MAIL_DEFAULT_SENDER = ('SantanaApp', 'daniel.santana3465@alumnos.udg.mx')

config = {
    "Development": DevelopmentConfig
}
