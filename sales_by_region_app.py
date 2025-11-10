import marimo
import pandas as pd
import plotly.express as px

__generated_with = "marimo"
app = marimo.App()


@app.cell
def sales_data():
    # Sample sales data by region
    data = {
        "Region": ["North", "South", "East", "West", "Central"],
        "Sales": [15000, 12000, 18000, 10000, 14000]
    }
    df = pd.DataFrame(data)
    return df


@app.cell
def bar_chart(df):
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
    return fig


@app.cell
def show_chart(fig):
    # Display the chart in the Marimo app
    import marimo as mo
    mo.ui.plotly(fig)