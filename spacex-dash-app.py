# Import required libraries
import pandas as pd
import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output
import plotly.express as px


# ============================================================
# LOAD DATA
# ============================================================

# Read the SpaceX launch data
spacex_df = pd.read_csv("spacex_launch_dash.csv")

# Find minimum and maximum payload
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()


# ============================================================
# CREATE DASH APPLICATION
# ============================================================

app = dash.Dash(__name__)


# ============================================================
# APP LAYOUT
# ============================================================

app.layout = html.Div(children=[

    # Dashboard title
    html.H1(
        'SpaceX Launch Records Dashboard',
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'font-size': 40
        }
    ),

    # --------------------------------------------------------
    # TASK 1: Launch Site Drop-down
    # --------------------------------------------------------

    dcc.Dropdown(
        id='site-dropdown',
        options=[
            {
                'label': 'All Sites',
                'value': 'ALL'
            }
        ] + [
            {
                'label': site,
                'value': site
            }
            for site in spacex_df['Launch Site'].unique()
        ],
        value='ALL',
        placeholder='Select a Launch Site here',
        searchable=True
    ),

    html.Br(),

    # --------------------------------------------------------
    # TASK 2: Success Pie Chart
    # --------------------------------------------------------

    html.Div(
        dcc.Graph(
            id='success-pie-chart'
        )
    ),

    html.Br(),

    # --------------------------------------------------------
    # TASK 3: Payload Range Slider
    # --------------------------------------------------------

    html.P("Payload range (Kg):"),

    dcc.RangeSlider(
        id='payload-slider',
        min=0,
        max=10000,
        step=1000,
        value=[min_payload, max_payload],
        marks={
            0: '0',
            1000: '1000',
            2000: '2000',
            3000: '3000',
            4000: '4000',
            5000: '5000',
            6000: '6000',
            7000: '7000',
            8000: '8000',
            9000: '9000',
            10000: '10000'
        }
    ),

    html.Br(),

    # --------------------------------------------------------
    # TASK 4: Payload vs Launch Outcome Scatter Chart
    # --------------------------------------------------------

    html.Div(
        dcc.Graph(
            id='success-payload-scatter-chart'
        )
    )

])


# ============================================================
# TASK 2 CALLBACK
# ============================================================

@app.callback(
    Output(
        component_id='success-pie-chart',
        component_property='figure'
    ),
    Input(
        component_id='site-dropdown',
        component_property='value'
    )
)
def get_pie_chart(entered_site):

    # If ALL sites are selected
    if entered_site == 'ALL':

        # Use all launch records
        filtered_df = spacex_df

        # Create pie chart
        fig = px.pie(
            filtered_df,
            names='class',
            title='Success vs Failure for All Sites'
        )

    # If a specific launch site is selected
    else:

        # Filter dataframe by selected launch site
        filtered_df = spacex_df[
            spacex_df['Launch Site'] == entered_site
        ]

        # Create pie chart
        fig = px.pie(
            filtered_df,
            names='class',
            title='Success vs Failure for ' + entered_site
        )

    return fig


# ============================================================
# TASK 4 CALLBACK
# ============================================================

@app.callback(
    Output(
        component_id='success-payload-scatter-chart',
        component_property='figure'
    ),
    [
        Input(
            component_id='site-dropdown',
            component_property='value'
        ),
        Input(
            component_id='payload-slider',
            component_property='value'
        )
    ]
)
def get_scatter_plot(entered_site, payload_range):

    # Get selected payload range
    low, high = payload_range

    # Filter according to payload range
    filtered_df = spacex_df[
        (spacex_df['Payload Mass (kg)'] >= low) &
        (spacex_df['Payload Mass (kg)'] <= high)
    ]

    # --------------------------------------------------------
    # ALL sites selected
    # --------------------------------------------------------

    if entered_site == 'ALL':

        fig = px.scatter(
            filtered_df,
            x='Payload Mass (kg)',
            y='class',
            color='Booster Version Category',
            title='Payload Mass vs. Launch Outcome'
        )

    # --------------------------------------------------------
    # Specific site selected
    # --------------------------------------------------------

    else:

        # Filter by launch site
        filtered_df = filtered_df[
            filtered_df['Launch Site'] == entered_site
        ]

        fig = px.scatter(
            filtered_df,
            x='Payload Mass (kg)',
            y='class',
            color='Booster Version Category',
            title='Payload Mass vs. Launch Outcome for ' + entered_site
        )

    return fig


# ============================================================
# RUN THE APPLICATION
# ============================================================

if __name__ == '__main__':
    app.run()