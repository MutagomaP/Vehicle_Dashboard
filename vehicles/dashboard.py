import pandas as pd
import plotly.express as px
from plotly.offline import plot
def frequency_table(df):
    manufacturer_counts = df["manufacturer"].value_counts().reset_index()
    manufacturer_counts.columns = ["Manufacturer", "Count"]

    return manufacturer_counts.to_html(
        classes="table table-hover table-striped table-bordered align-middle text-center",
        index=False,
    )



# 2️ Full Dataset
def full_dataset_table(df):
    return df.to_html(
        classes="table table-hover table-striped table-bordered align-middle",
        index=False,
    )


def display_my_dataset(df):
    # Simple alias to keep views/templates readable
    return full_dataset_table(df)



# 3️ Describe Table
def describe_table(df):
    description = df.describe(include="all")

    return description.to_html(
        classes="table table-hover table-striped table-bordered align-middle text-center",
        float_format="%.2f",
    )



# 4️ Group By Selling Price
def group_by_selling_price(df):
    new_df = df.copy()
    new_df["profit"] = new_df["selling_price"] - new_df["wholesale_price"]
    new_df["profit or loss"] = new_df["profit"].apply(
        lambda x: "Profit" if x > 0 else ("Loss" if x < 0 else "Break-even")
    )
    grouped = (
        new_df.groupby(["manufacturer", "fuel_type", "transmission"]).agg(
            {
                "selling_price": ["count", "sum"],
                "wholesale_price": ["sum"],
                "profit": ["sum"],
                "profit or loss": lambda x: x.value_counts().idxmax(),
            }
        )
        .rename(columns={"selling_price": "Vehicle Count"})
        .reset_index()
    )

    return grouped.to_html(
        classes="table table-hover table-striped table-bordered align-middle text-center",
        index=False,
    )



# 5️ Pivot Table
def pivot_table_analysis(df):
    pivot = pd.pivot_table(
        df,
        values="selling_price",
        index="manufacturer",
        columns="fuel_type",  # Changed from "fuel"
        aggfunc="mean",
    ).round(2)

    return pivot.to_html(
        classes="table table-hover table-striped table-bordered align-middle text-center"
    )



# 6️ Cross Tabulation
def crosstab_analysis(df):
    cross_tab = pd.crosstab(
        index=[df["manufacturer"], df["body_type"]],
        columns=[df["fuel_type"], df["transmission"]],
        values=df["selling_price"],
        aggfunc=["count", "mean", "sum"],
        margins=True,
    )

    return cross_tab.to_html(
        classes="table table-hover table-striped table-bordered align-middle text-center"
    )


def sunburst_chart(df):
    """
    Build a hierarchical sunburst chart for better visual exploration of vehicle data.

    Hierarchy: Manufacturer → Body Type → Fuel Type
    Size/Color: Total selling_price per segment
    """
    fig = px.sunburst(
        df,
        path=["manufacturer", "body_type", "fuel_type"],
        values="selling_price",
        # Color by manufacturer so each brand has a distinct hue
        color="manufacturer",
        title="Sales Distribution by Manufacturer, Body Type, and Fuel Type",
    )

    # Show labels and numeric values directly on the chart
    fig.update_traces(textinfo="label+value+percent entry")

    fig.update_layout(
        margin=dict(t=40, l=0, r=0, b=0),
    )

    # Return as an embeddable HTML <div>
    return plot(fig, output_type="div", include_plotlyjs="cdn")


def treemap_chart(df):
    """
    Treemap visualization for hierarchical vehicle sales.

    Hierarchy: Manufacturer → Body Type → Fuel Type
    Size/Color: Total selling_price per segment
    """
    fig = px.treemap(
        df,
        path=["manufacturer", "body_type", "fuel_type"],
        values="selling_price",
        # Color by manufacturer so each brand has a distinct hue
        color="manufacturer",
        title="Sales Treemap by Manufacturer, Body Type, and Fuel Type",
    )

    # Show labels and numeric values directly on the tiles
    fig.update_traces(textinfo="label+value+percent entry")

    fig.update_layout(
        margin=dict(t=40, l=0, r=0, b=0),
    )

    return plot(fig, output_type="div", include_plotlyjs=False)