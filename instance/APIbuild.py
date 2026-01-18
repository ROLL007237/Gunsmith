import requests
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models.models import Gun

engine = create_engine("sqlite:///gunsmith.db")
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()


def run_query(query):
    headers = {"Content-Type": "application/json"}
    response = requests.post('https://api.tarkov.dev/graphql', headers=headers, json={'query': query})
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception("Query failed to run by returning code of {}. {}".format(response.status_code, query))


new_query = """
{
    items {
        name
        inspectImageLink
        categories {
        name
        }
    }
}
"""

results = run_query(new_query)
guns = []
images = []

for result in results.get('data').get('items'):
    if result.get('categories')[1].get('name') == 'Weapon':
        if not (result['name'] in guns):
            guns.append(result['name'])
            images.append(result['inspectImageLink'])



for index,name in enumerate(guns):
    gun = Gun(
        name=name,
        image=images[index]
        )
    session.add(gun)
session.commit()