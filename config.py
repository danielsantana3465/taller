class Config:
    SECRET_KEY = "RANFLA_NUEVA2026"
    DEBUG = True


class DevelopmentConfig(Config):
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = 'mysql'
    MYSQL_DB = 'taller'
<<<<<<< HEAD
    MAIL_SERVER = 'smtp.gmail.com'
=======
    MAIL_SERVER = 'smtp.example.com'
>>>>>>> 05dc54fa4b6b2fe07a3553bb4f67d23c6e964856
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_USERNAME = 'daniel.santana3465@alumnos.udg.mx'
<<<<<<< HEAD
    MAIL_PASSWORD = 'fnuroswjfjwdlkwo'
    MAIL_DEFAULT_SENDER = ('SantanaApp', 'daniel.santana3465@alumnos.udg.mx')
=======
    MAIL_PASSWORD = 'PQbFh62squbxp2Yh'
    MAIL_DEFAULT_SENDER = 'no-reply@example.com'
>>>>>>> 05dc54fa4b6b2fe07a3553bb4f67d23c6e964856


config = {
    "Development": DevelopmentConfig
}