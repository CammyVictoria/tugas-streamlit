# Getting Started

**Create Virtual Environment**
```bash
python3 -m venv venv
```

**Activate Vitual Environment**

* Windows
```bash
venv/Scripts/activae
```

* Linux
```bash
venv/bin/activate
```

* Mac
```bash
source venv/bin/activate
```

**Install Dependencies**
```bash
uv pip install -r requirements.txt
```

# View the dashboard
## Run on Local
Open your terminal and type

```bash
streamlit run ./dashboard.py
```

You'll get this message
![link](streamlit_link.png)

Open the url on your browser and you're set to go.

# Features
- Showing Top 3 Movies based on IMDB Score
```py
for i, row in enumerate(df_top.itertuples()):
    with cols[i]:
        st.image(row._4, use_container_width=True)
        st.markdown(f"**#{row.Rank} – {row.Title}**")
        st.caption(f"IMDB Score: {row.Rating}")
        st.caption(f"Age Rating: {row.Certificate}")
```

- Showing Movie Releasing Trend per-Year
```py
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
```

This feature is also included with the sidebar filter where you can choose to see the movie releasing trend for the age rating group you chose.
```py
st.sidebar.header("Filter by Age Rating")
certificates = df['Certificate'].dropna().unique().tolist()
selected_cert = st.sidebar.selectbox("Pilih Certificate:", ["All"] + certificates)
```