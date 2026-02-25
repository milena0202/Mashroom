import streamlit as st
import requests

st.title('Mushrooms')

api_url = 'http://127.0.0.1:8003/predict/'


cap_shape = st.selectbox('Форма шляпки', ['c', 'f', 'k', 's', 'x'])
cap_surface = st.selectbox('Поверхность шляпки', ['g', 's', 'y'])
cap_color = st.selectbox('Цвет шляпки', ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y'])
bruises = st.selectbox('Есть повреждения?', ['t'])
odor = st.selectbox('Запах', ['c', 'f', 'l', 'm', 'n', 'p', 's', 'y'])
gill_attachment = st.selectbox('Крепление пластинок', ['f'])
gill_spacing = st.selectbox('Расстояние пластинок', ['w'])
gill_size = st.selectbox('Размер пластинок', ['n'])
gill_color = st.selectbox('Цвет пластинок', ['e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y'])
stalk_shape = st.selectbox('Форма ножки', ['t'])
stalk_root = st.selectbox('Корень ножки', ['c', 'e', 'r'])
stalk_surface_above_ring = st.selectbox('Поверхность над кольцом', ['k', 's', 'y'])
stalk_surface_below_ring = st.selectbox('Поверхность под кольцом', ['k', 's', 'y'])
stalk_color_above_ring = st.selectbox('Цвет над кольцом', ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])
stalk_color_below_ring = st.selectbox('Цвет под кольцом', ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])
veil_color = st.selectbox('Цвет покрывала', ['o', 'w', 'y'])
ring_number = st.selectbox('Количество колец', ['o', 't'])
ring_type = st.selectbox('Тип кольца', ['f', 'l', 'n', 'p'])
spore_print_color = st.selectbox('Цвет спор', ['h', 'k', 'n', 'o', 'r', 'u', 'w', 'y'])
population = st.selectbox('Популяция', ['c', 'n', 's', 'v', 'y'])
habitat = st.selectbox('Среда обитания', ['g', 'l', 'm', 'p', 'u', 'w'])


mushroom_data = {
    "cap_shape": cap_shape,
    "cap_surface": cap_surface,
    "cap_color": cap_color,
    "bruises": bruises,
    "odor": odor,
    "gill_attachment": gill_attachment,
    "gill_spacing": gill_spacing,
    "gill_size": gill_size,
    "gill_color": gill_color,
    "stalk_shape": stalk_shape,
    "stalk_root": stalk_root,
    "stalk_surface_above_ring": stalk_surface_above_ring,
    "stalk_surface_below_ring": stalk_surface_below_ring,
    "stalk_color_above_ring": stalk_color_above_ring,
    "stalk_color_below_ring": stalk_color_below_ring,
    "veil_color": veil_color,
    "ring_number": ring_number,
    "ring_type": ring_type,
    "spore_print_color": spore_print_color,
    "population": population,
    "habitat": habitat
}


if st.button("Проверить гриб"):
    try:
        answer = requests.post(api_url, json=mushroom_data, timeout=10)

        if answer.status_code == 200:
            result = answer.json()

            if result.get("prediction") == "e":
                st.success("съедобный")
            else:
                st.error("ядовитый")

            st.json(result)

        else:
            st.error(f'Ошибка: {answer.status_code}')

    except requests.exceptions.RequestException:
        st.error('Не подключено')