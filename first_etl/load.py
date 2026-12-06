from sqlalchemy import create_engine
import settings

def load_data_to_postgres(df):
    engine = create_engine(f'postgresql://{settings.user}:{settings.password}@{settings.host}:{settings.port}/{settings.db_name}')
    df.to_sql('store1', engine, if_exists='replace', index=False)
    print('Data successfully loaded')
