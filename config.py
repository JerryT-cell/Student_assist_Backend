import os



absolute_path = os.path.dirname(__file__)
relative_path = "db"
full_path = os.path.join(absolute_path, relative_path)

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')