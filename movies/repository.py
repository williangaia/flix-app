import requests
import streamlit as st

from login.service import logout


class MovieRepository:
    def __init__(self):
        self.__base_url = 'http://127.0.0.1:8000/api/v1/'
        self.__movies_url = f'{self.__base_url}movies/'
        self.__hearders = {'Authorization': f'Bearer {st.session_state.token}'}

    def get_movies(self):
        response = requests.get(
            url=self.__movies_url,
            headers=self.__hearders,
        )
        if response.status_code == 200:
            return response.json()
        if response.status_code == 401:
            logout()
            return None
        raise Exception(f'Erro ao obter dados de API ({response.status_code})')

    def create_movie(self, movie):
        response = requests.post(
            url=self.__movies_url,
            headers=self.__hearders,
            data=movie,
        )
        if response.status_code == 201:
            return response.json()
        if response.status_code == 401:
            logout()
            return None
        raise Exception(f'Erro ao obter dados de API ({response.status_code})')

    def get_movie_stats(self):
        response = requests.get(
            url=f'{self.__movies_url}stats/',
            headers=self.__hearders,
        )
        if response.status_code == 200:
            return response.json()
        if response.status_code == 401:
            logout()
            return None
        raise Exception(f'Erro ao obter dados de API ({response.status_code})')
