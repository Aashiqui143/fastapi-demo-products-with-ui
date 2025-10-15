from sqlalchemy.orm import sessionmaker
#import sqlalchemy as sql 
from sqlalchemy import Column,create_engine,MetaData,Integer,String,Table,text
from urllib.parse import quote

username = 'root'
password = quote('Aashiqui@143#Sql')
host = "127.0.0.1"
port = '3306'
database_name = 'sample'

# # Create the connection string
connection_string = f"mysql+pymysql://{username}:{password}@{host}:{port}/{database_name}"
#connection_string = r"sqlite:///_database.db"
engine = create_engine(connection_string)
session = sessionmaker(autocommit = False, autoflush = False, bind = engine)
# metadata = MetaData()
# users_table = Table(
#     "users",
#     metadata,
#     Column("id", Integer, primary_key=True),
#     Column("name", String),
#     Column("email", String),
# )
# metadata.create_all(engine)

# # Insert data
# with engine.connect() as connection:
#     connection.execute(users_table.insert().values(name="Alice", email="alice@example.com"))
#     connection.execute(users_table.insert().values(name="Bob", email="bob@example.com"))
#     connection.commit()

# # Query data
# with engine.connect() as connection:
#     result = connection.execute(text("SELECT * FROM users"))
#     for row in result:
#         print(row)