import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

df = pd.read_csv("netflix.csv")

# Charts
rating_chart = px.histogram(df, x="rating",
                            title="Rating Distribution")

year_chart = px.histogram(df, x="release_year",
                          title="Release Year Trend")

score_chart = px.scatter(df,
                         x="release_year",
                         y="user_rating_score",
                         size="user_rating_size",
                         title="User Rating Score Trend")

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Netflix Ratings Dashboard"),

    html.H3(f"Total Titles: {len(df)}"),

    dcc.Graph(figure=rating_chart),
    dcc.Graph(figure=year_chart),
    dcc.Graph(figure=score_chart)
])

if __name__ == "__main__":
    app.run(debug=True)



