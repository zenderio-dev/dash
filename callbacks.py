import plotly.express as px
from dash import Input, Output
from data import df, MEASURE_LABELS


def register_callbacks(app):

    @app.callback(
        Output("line-chart", "figure"),
        Input("country-dropdown", "value"),
        Input("line-y-dropdown", "value"),
    )
    def update_line(countries, measure):

        if not countries:
            return px.line(title="Select countries")

        filtered = df[df["country"].isin(countries)]

        fig = px.line(
            filtered,
            x="year",
            y=measure,
            color="country",
            markers=True,
            template="plotly_dark",
            title=f"{MEASURE_LABELS[measure]} comparison"
        )

        return fig


    @app.callback(
        Output("bubble-chart", "figure"),
        Output("top15-chart", "figure"),
        Output("pie-chart", "figure"),
        Input("year-slider", "value"),
        Input("bubble-x-dropdown", "value"),
        Input("bubble-y-dropdown", "value"),
        Input("bubble-size-dropdown", "value"),
    )
    def update_cross(year, x_axis, y_axis, size):

        filtered = df[df["year"] == year]

        bubble = px.scatter(
            filtered,
            x=x_axis,
            y=y_axis,
            size=size,
            color="continent",
            hover_name="country",
            template="plotly_dark",
            size_max=60,
            title="Country comparison"
        )

        top15 = filtered.nlargest(15, "pop")

        bar = px.bar(
            top15,
            x="country",
            y="pop",
            color="continent",
            template="plotly_dark",
            title="Top 15 population"
        )

        pie_df = filtered.groupby("continent", as_index=False)["pop"].sum()

        pie = px.pie(
            pie_df,
            names="continent",
            values="pop",
            template="plotly_dark",
            title="Population by continent"
        )

        return bubble, bar, pie
