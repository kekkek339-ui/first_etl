import pandas as pd
import argostranslate.translate
def transform_data(content):
    content = content.copy()
    for column in content:
        title = argostranslate.translate.translate(str(column['title']), "en", "ru")
        column['title'] = title
        description = argostranslate.translate.translate(str(column['description']), "en", "ru")
        column['description'] = description
        column['price'] = round(column['price']*83)
        column['rating'] = column['rating']['rate']

    df = pd.DataFrame(content)
    print('Data successfully Transformed')
    return df


