import plotly.graph_objects as go
from plotly.subplots import make_subplots


def create_dashboard(df, metrics=None):
    print("Generating interactive dashboard...")

    fig = make_subplots(
        rows=3, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.07,
        subplot_titles=("Electricity Generation Mix (MW)", "Carbon Intensity (gCO2eq/kWh)", "Day-Ahead Spot Price (EUR/MWh)")
    )

    colors = {'Wind': '#00b4d8', 'Solar': '#ffb703', 'Coal': '#2b2d42', 'Gas': '#d90429', 'Other': '#8d99ae'}

    for col in ['Coal', 'Gas', 'Other', 'Wind', 'Solar']:
        fig.add_trace(
            go.Scatter(x=df.index, y=df[col], name=col, stackgroup='one', mode='none', fillcolor=colors[col]),
            row=1, col=1
        )

    fig.add_trace(
        go.Scatter(x=df.index, y=df['CO2_Intensity_g_kWh'], name='CO2 Intensity', line=dict(color='black', width=2)),
        row=2, col=1
    )

    fig.add_trace(
        go.Scatter(x=df.index, y=df['Day_Ahead_Price_EUR_MWh'], name='Spot Price', line=dict(color='#e63946', width=1.8)),
        row=3, col=1
    )
    fig.add_hline(y=0, line_color="gray", line_width=1, row=3, col=1)

    title = "German Grid Analysis (Last 100 Days)"
    if metrics:
        title += (
            f"<br><sup>Baseload: €{metrics['baseload']:.1f}/MWh | "
            f"Solar Capture: €{metrics['solar_capture']:.1f} ({metrics['solar_rate']:.0f}%) | "
            f"Wind Capture: €{metrics['wind_capture']:.1f} ({metrics['wind_rate']:.0f}%) | "
            f"Negative Hours: {metrics['neg_hours']}</sup>"
        )

    fig.update_layout(height=1000, title_text=title, hovermode="x unified", template="plotly_white")
    fig.write_html("dashboard.html", auto_open=True)