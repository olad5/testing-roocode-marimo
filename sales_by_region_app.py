# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo>=0.17.0",
#     "pandas==2.3.3",
#     "plotly==6.4.0",
#     "pyzmq",
# ]
# ///

import marimo

__generated_with = "0.17.7"
app = marimo.App()


@app.cell
def import_pd():
    import pandas as pd
    return (pd,)


@app.cell
def import_px():
    import plotly.express as px
    return (px,)


@app.cell
def sales_data(pd):
    # Sample sales data by region
    data = {
        "Region": ["North", "South", "East", "West", "Central"],
        "Sales": [15000, 12000, 18000, 10000, 14000]
    }
    df = pd.DataFrame(data)
    return (df,)

@app.cell
def total_sales_label(df):
    import marimo as mo
    total = df["Sales"].sum()
    return mo.ui.text(f"<b>Total Sales: {total}</b>", unsafe_allow_html=True)

@app.cell
def bar_chart(df, px):
    # Create a bar chart using Plotly
    fig = px.bar(
        df,
        x="Region",
        y="Sales",
        title="Sales by Region",
        text_auto=True,
        color="Region"
    )
    fig.update_layout(yaxis_title="Sales", xaxis_title="Region")
    return (fig,)


@app.cell
def show_chart(fig):
    # Display the chart in the Marimo app
    import marimo as mo
    mo.ui.plotly(fig)
    return


if __name__ == "__main__":
    app.run()
