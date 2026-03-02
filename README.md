## Vehicle ML Dashboard

This project is a small Django-based web application for exploring a vehicle dataset through HTML tables and interactive charts. It loads data from `dummy_data/vehicles_data_1000.csv`, prepares summary views in the `vehicles` app, and presents them in a Bootstrap-styled dashboard page for quick visual analysis of manufacturers, body types, fuel types, and prices.

### Main Features

- **Data loading**: Reads a CSV file of vehicle records (prices, wholesale prices, manufacturer, body type, fuel type, transmission, etc.) into a Pandas DataFrame.
- **Tabular exploration**: Renders the full dataset and key statistical summaries as responsive HTML tables that can be scrolled and inspected directly in the browser.
- **Aggregated insights**: Provides grouped and pivoted views so you can compare segments such as manufacturers, fuel types, body types, and transmission combinations.
- **Interactive visualizations**: Uses Plotly to display hierarchical charts (sunburst and treemap) that let you drill down from manufacturer to body type and fuel type, with values and percentages visible on the shapes.
- **Dashboard layout**: Wraps everything in a single-page dashboard template using Bootstrap, with a side navigation menu and scrollable content sections.

### Project Structure (high level)

- **`vehicles/`**: Django app that contains the view logic, data preparation, and HTML templates for the dashboard.
- **`vehicles/templates/vehicles/index.html`**: The main dashboard page that hosts the tables and Plotly visualizations.
- **`dummy_data/vehicles_data_1000.csv`**: Sample dataset used to drive the dashboard.

To run the project, set up a Python environment with Django, Pandas, and Plotly installed, apply any necessary Django settings/migrations, and start the development server; visiting the configured route for the `vehicles` app will display the dashboard.
