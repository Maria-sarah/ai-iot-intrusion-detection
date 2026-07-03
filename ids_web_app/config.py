# class Config:
#     SECRET_KEY = "super_secret_key"
#     SQLALCHEMY_DATABASE_URI = "mysql://root:@localhost/ids_dashboard"
#     #SQLALCHEMY_DATABASE_URI = "mysql://root:pass@localhost/ids_dashboard"
#     SQLALCHEMY_TRACK_MODIFICATIONS = False
class Config:
    SECRET_KEY = "super_secret_key"
    SQLALCHEMY_DATABASE_URI = "mysql://root:root@localhost/ids_dashboard"
    SQLALCHEMY_TRACK_MODIFICATIONS = False