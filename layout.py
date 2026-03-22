from dash import html, dcc
from data import COUNTRY_OPTIONS, MEASURE_OPTIONS, YEARS


def create_layout():

    return html.Div(

        style={
            "backgroundColor": "#111827",
            "color": "white",
            "minHeight": "100vh",
            "padding": "20px",
            "fontFamily": "Segoe UI"
        },

        children=[

            html.H1(
                "Global Development Dashboard",
                style={"textAlign": "center"}
            ),

            # фильтры
            html.Div(

                style={
                    "display": "flex",
                    "flexWrap": "wrap",
                    "gap": "15px",
                    "marginBottom": "30px"
                },

                children=[

                    dcc.Dropdown(
                        id="country-dropdown",
                        options=COUNTRY_OPTIONS,
                        value=["United States", "China"],
                        multi=True,
                        style={"width": "250px",
                               "backgroundColor": "white",
                                "color": "black"}
                    ),

                    dcc.Dropdown(
                        id="line-y-dropdown",
                        options=MEASURE_OPTIONS,
                        value="lifeExp",
                        style={"width": "200px",
                               "backgroundColor": "white",
                               "color": "black"}
                    ),

                    dcc.Dropdown(
                        id="bubble-x-dropdown",
                        options=MEASURE_OPTIONS,
                        value="gdpPercap",
                        style={"width": "200px",
                               "backgroundColor": "white",
                               "color": "black"}
                    ),

                    dcc.Dropdown(
                        id="bubble-y-dropdown",
                        options=MEASURE_OPTIONS,
                        value="lifeExp",
                        style={"width": "200px",
                               "backgroundColor": "white",
                               "color": "black"}
                    ),

                    dcc.Dropdown(
                        id="bubble-size-dropdown",
                        options=MEASURE_OPTIONS,
                        value="pop",
                        style={"width": "200px",
                               "backgroundColor": "white",
                               "color": "black"}
                    ),
                ]
            ),

            html.Div(
                style={"marginBottom": "40px"},
                children=[
                    dcc.Slider(
                        id="year-slider",
                        min=min(YEARS),
                        max=max(YEARS),
                        value=max(YEARS),
                        step=None,
                        marks={
                            int(y): {"label": str(y), "style": {"color": "white"}}
                            for y in YEARS
                        }
                    )
                ]
            ),

            # графики
            html.Div(

                style={
                    "display": "grid",
                    "gridTemplateColumns": "2fr 1fr",
                    "gap": "20px"
                },

                children=[

                    dcc.Graph(id="line-chart"),

                    html.Div([
                        dcc.Graph(id="bubble-chart"),
                        dcc.Graph(id="top15-chart"),
                        dcc.Graph(id="pie-chart")
                    ])

                ]
            )

        ]
    )
