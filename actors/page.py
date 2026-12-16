import pandas as pd
import streamlit as st
from st_aggrid import AgGrid

actors = [
    {
        'id': 1,
        'name': 'Leonardo di Caprio',
    },
    {
        'id': 2,
        'name': 'Chris Rock',
    },
    {
        'id': 3,
        'name': 'Silvester Stallone',
    },
]


def show_actors():
    st.write('Lista de Gêneros:')

    AgGrid(
        data=pd.DataFrame(actors),
        reload_data=True,
        key='actors_grid',
    )

    st.title('Cadastrar novo(a) Ator/Atriz')
    name = st.text_input('Nome do(a) Ator/Atriz')
    if st.button('Cadastrar'):
        st.success(f'Ator/Atriz "{name}" cadastrado(a) com sucesso!')
