import pandas as pd
from django.shortcuts import render

from .dashboard import display_my_dataset, frequency_table, sunburst_chart, treemap_chart


def dashboard_view(request):
    queryset = pd.read_csv("dummy_data/vehicles_data_1000.csv")
    df = pd.DataFrame(queryset)

    return render(
        request,
        "vehicles/index.html",
        {
            "frequency_table": frequency_table(df),
            "dataset_table": display_my_dataset(df),
            "sunburst_chart": sunburst_chart(df),
            "treemap_chart": treemap_chart(df),
        },
    )
