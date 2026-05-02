import os

class Config:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DEFAULT_DB_PATH = os.path.join(BASE_DIR, 'glenigan_fs.db')
    
    DB_PATH = os.getenv('NORTHSTAR_DB_PATH', DEFAULT_DB_PATH)
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{DB_PATH}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    

    SQLALCHEMY_ENGINE_OPTIONS = {
        "connect_args": {"check_same_thread": False},
        "pool_size": 5,
        "max_overflow": 10,
        "pool_timeout": 30
    }
