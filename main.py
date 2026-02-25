from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import uvicorn
import numpy as np


class MushroomPredict(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str


model = joblib.load('random_model.pkl')
scaler = joblib.load('scaler (8).pkl')

mushroom_app = FastAPI()


categories = {
    'cap_shape': ['c', 'f', 'k', 's', 'x'],
    'cap_surface': ['g', 's', 'y'],
    'cap_color': ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y'],
    'bruises': ['t', 'f'],
    'odor': ['c', 'f', 'l', 'm', 'n', 'p', 's', 'y'],
    'gill_attachment': ['f'],
    'gill_spacing': ['w'],
    'gill_size': ['n'],
    'gill_color': ['e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y'],
    'stalk_shape': ['t'],
    'stalk_root': ['c', 'e', 'r'],
    'stalk_surface_above_ring': ['k', 's', 'y'],
    'stalk_surface_below_ring': ['k', 's', 'y'],
    'stalk_color_above_ring': ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'],
    'stalk_color_below_ring': ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'],
    'veil_color': ['o', 'w', 'y'],
    'ring_number': ['o', 't'],
    'ring_type': ['f', 'l', 'n', 'p'],
    'spore_print_color': ['h', 'k', 'n', 'o', 'r', 'u', 'w', 'y'],
    'population': ['c', 'n', 's', 'v', 'y'],
    'habitat': ['g', 'l', 'm', 'p', 'u', 'w'],
}


@mushroom_app.post('/predict/', response_model=dict)
async def predict_mushroom(mushroom: MushroomPredict):

    mushroom_dict = mushroom.model_dump()

    mushroom_data = []

    for feature, values in categories.items():
        value = mushroom_dict.get(feature)
        encoded = [1 if value == v else 0 for v in values]
        mushroom_data.extend(encoded)

    mushroom_array = np.array([mushroom_data])

    pred = model.predict(mushroom_array)[0]

    answer = 'Edible' if pred == 'e' else 'Poisonous'

    return {'Answer': answer}


if __name__ == '__main__':
    uvicorn.run(mushroom_app, host='127.0.0.1', port=8003)