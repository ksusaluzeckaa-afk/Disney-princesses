import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Disney princesses", layout="wide")
st.title('Disney princesses')
st.markdown("Интерактивный гид по 25 официальным и неофициальным принцессам Disney: интеративная карта реальных мест в нашем мире, где, и в какое время, происходят события фильмов, различные подборки, и главные саундтреки, которые не надо искать самому - переходи по готовой ссылке на spotify и добавляй себе в плейлист!")


st.image("ultimate-disney-princess-lineup.jpeg.webp", use_container_width=True)

@st.cache_data
def load_data():
    return pd.read_excel("Диснеевские принцессы2.xlsx")

df = load_data()

st.sidebar.header("Фильтры")
y_min, y_max = int(df["год выхода"].min()), int(df["год выхода"].max())
years = st.sidebar.slider("Год выхода", y_min, y_max, (y_min, y_max))
official_status = st.sidebar.multiselect("Официальная/неофициальная принцесса Disney", sorted(df["официальная/неофициальная принцесса Disney"].dropna().unique()))
sequel = st.sidebar.multiselect("Продолжение", sorted(df["наличие продолжения"].dropna().unique()))
royal = st.sidebar.multiselect("Королевский статус", sorted(df["королевский статус"].dropna().unique()))
pet_helper = st.sidebar.multiselect("Животное-помощник", sorted(df["животное-помощник"].dropna().unique()))

f = df[df["год выхода"].between(*years)]

if official_status:
    f = f[f["официальная/неофициальная принцесса Disney"].isin(official_status)]
if sequel:
    f = f[f["наличие продолжения"].isin(sequel)]
if royal:
    f = f[f["королевский статус"].isin(royal)]
if pet_helper:
    f = f[f["животное-помощник"].isin(pet_helper)]

c1, c2 = st.columns(2)
c1.metric("Количество фильмов", f["название фильма"].nunique())
c2.metric("Средний рейтинг IMDb", round(f.drop_duplicates("название фильма")["рейтинг IMDb"].mean(), 2))

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Карта", "Рейтинг", "Ремейки", "Песни", "Время действий в фильме", "Места действий в фильмах"])

with tab1:
    pts = f.rename(columns={"широта": "lat", "долгота": "lon", }).dropna(subset = ["lat", "lon"])
    fig = px.scatter_map(
        pts,
        lat = "lat",
        lon = "lon",
        color = "имя принцессы",
        hover_name = "имя принцессы",
        hover_data = ["название фильма", "место действия в нашем мире"],
        zoom = 2,
        height = 500
    )
    fig.update_layout(map_style = "carto-positron", margin = {"r":0, "t":0, "l":0, "b":0})
    fig.update_traces(marker = dict(size = 12))
    st.plotly_chart(fig, use_container_width = True)

with tab2:
    rating = f.groupby("название фильма")["рейтинг IMDb"].mean().sort_values(ascending=False)
    st.bar_chart(rating)

with tab3:
    st.bar_chart(f["наличие ремейка"].value_counts())
    st.dataframe(f[["название фильма", "наличие ремейка"]], hide_index=True)

with tab4:
    st.dataframe(
        f[["имя принцессы", "название фильма", "популярная песня", "ссылка на spotify"]],
        column_config={"ссылка на spotify": st.column_config.LinkColumn("Spotify", display_text="Слушать")},
        hide_index=True,
    )

with tab5:
    st.subheader("В какое время происходят события фильмов")
    st.dataframe(
        f[["название фильма", "имя принцессы", "время действий в мультфильме"]],
        use_container_width=True,
        hide_index=True
    )

with tab6:
    st.subheader("Места действий в самих фильмах")
    st.dataframe(
        f[["название фильма", "место действия в фильме"]]б
        use_container_width=True,
        hide_index=True
    )
