import plotly.express as px


def fraud_pie_chart(df):

    counts = df["Class"].value_counts()

    fig = px.pie(
        values=counts.values,
        names=["Genuine", "Fraud"],
        hole=0.55,
        color=["Genuine", "Fraud"],
        color_discrete_map={
            "Genuine": "#2E8B57",
            "Fraud": "#DC143C"
        }
    )

    fig.update_layout(
        title="Fraud Distribution"
    )

    return fig


def amount_histogram(df):

    fig = px.histogram(
        df,
        x="Amount",
        nbins=60
    )

    fig.update_layout(
        title="Transaction Amount Distribution"
    )

    return fig


def time_histogram(df):

    fig = px.histogram(
        df,
        x="Time",
        nbins=60
    )

    fig.update_layout(
        title="Transaction Time Distribution"
    )

    return fig