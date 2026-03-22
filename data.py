import plotly.express as px

df = px.data.gapminder()

MEASURE_OPTIONS = [
    {"label": "Life Expectancy", "value": "lifeExp"},
    {"label": "Population", "value": "pop"},
    {"label": "GDP per Capita", "value": "gdpPercap"},
]

MEASURE_LABELS = {
    "lifeExp": "Life Expectancy",
    "pop": "Population",
    "gdpPercap": "GDP per Capita",
}

COUNTRY_OPTIONS = [
    {"label": country, "value": country}
    for country in sorted(df["country"].unique())
]

YEARS = sorted(df["year"].unique())
