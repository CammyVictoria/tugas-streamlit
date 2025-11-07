import streamlit as st
import pandas as pd
import altair as alt

df = pd.read_csv('imdb_top_movies.csv')

# Title
st.title("IMDB Movie Dashboard")

df['Date'] = pd.to_datetime(df['Year'].astype(str) + '-01-01')

# Top 3 Movie

df_top = df[df['Rank'] <= 3][['Rank', 'Title', 'Certificate', 'Image URL', 'Rating']]

st.subheader("Top 3 Movies of All Time")

cols = st.columns(len(df_top))

for i, row in enumerate(df_top.itertuples()):
    with cols[i]:
        st.image(row._4, use_container_width=True)
        st.markdown(f"**#{row.Rank} – {row.Title}**")
        st.caption(f"IMDB Score: {row.Rating}")
        st.caption(f"Age Rating: {row.Certificate}")


# Line chart rilis film 
st.sidebar.header("Filter by Age Rating")
certificates = df['Certificate'].dropna().unique().tolist()
selected_cert = st.sidebar.selectbox("Pilih Certificate:", ["All"] + certificates)

if selected_cert != "All":
    df = df[df['Certificate'] == selected_cert]

df_per_year = (
    df.groupby('Date')
      .agg(movie_count=('Rank', 'count'))
      .reset_index()
)

st.subheader("Jumlah Film Rilis per Tahun")

chart = (
    alt.Chart(df_per_year)
    .mark_line(point=True)
    .encode(
        x=alt.X('Date:T', title='Tahun'),
        y=alt.Y('movie_count:Q', title='Jumlah Film'),
        tooltip=['Date:T', 'movie_count:Q']
    )
    .interactive()
)

st.altair_chart(chart, use_container_width=True)