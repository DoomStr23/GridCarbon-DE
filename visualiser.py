import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_dashboard(df):
    """
    Generates an interactive HTML dashboard using Plotly.
    """
    print(" Generating interactive dashboard...")
    
    # Create a layout with two stacked charts (Generation Mix and CO2)
    fig = make_subplots(
        rows=2, cols=1, 
        shared_xaxes=True, 
        vertical_spacing=0.1,
        subplot_titles=("Electricity Generation Mix (MW)", "Carbon Intensity (gCO2eq/kWh)")
    )
    
    # Define colors for our energy sources
    colors = {
        'Wind': '#00b4d8', 
        'Solar': '#ffb703', 
        'Coal': '#2b2d42', 
        'Gas': '#d90429', 
        'Other': '#8d99ae'
    }
    
    # Chart 1: Stacked Area Chart for Generation
    for col in ['Coal', 'Gas', 'Other', 'Wind', 'Solar']:
        fig.add_trace(
            go.Scatter(
                x=df.index, y=df[col], name=col, 
                stackgroup='one', mode='none', fillcolor=colors[col]
            ),
            row=1, col=1
        )
    
    # Chart 2: Line Chart for CO2 Intensity
    fig.add_trace(
        go.Scatter(
            x=df.index, y=df['CO2_Intensity_g_kWh'], 
            name='CO2 Intensity', line=dict(color='black', width=2)
        ),
        row=2, col=1
    )
    
    fig.update_layout(
        height=800, 
        title_text="German Grid Analysis (Last 100 Days)", 
        hovermode="x unified",
        template="plotly_white"
    )
    
    # Save the file to an interactive HTML page
    output_file = "dashboard.html"
    fig.write_html(output_file)
    print(f" Success! Open '{output_file}' in your web browser to see your work.")