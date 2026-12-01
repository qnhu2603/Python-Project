import pandas as pd
from sqlalchemy import create_engine, URL 
from dotenv import load_dotenv 
import os
load_dotenv()


df = pd.read_excel("Final_project_RFM/ecommerce retail.xlsx")
url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)
# Connect to PostgreSQL
engine = create_engine(url)

df.to_sql(
    schema="bronze",
    name="ecommerce",
    con=engine,
    if_exists="replace",
    index=False
)


