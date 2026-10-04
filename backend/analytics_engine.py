from backend.preprocessing import load_data

df = load_data()


def analyze_query(user_query):

    query = user_query.lower()

    # MONTHLY COMPLAINTS
    if (
        "month" in query
        or "monthly" in query
        or "trend" in query
    ):

        result_df = (
            df.groupby("Month")["Claim No"]
            .count()
            .reset_index()
        )

        return {
            "type": "line",
            "x": "Month",
            "y": "Claim No",
            "title": "Month-on-Month Complaints",
            "data": result_df
        }

    # MOST FAILED PARTS
    elif (
        "parts" in query
        or "replaced" in query
        or "failure" in query
    ):

        result_df = (
            df.groupby("part description")["quantity"]
            .sum()
            .reset_index()
            .sort_values(
                by="quantity",
                ascending=False
            )
            .head(10)
        )

        return {
            "type": "bar",
            "x": "part description",
            "y": "quantity",
            "title": "Top Failed Parts",
            "data": result_df
        }

    # DEALER ANALYSIS
    elif "dealer" in query:

        result_df = (
            df.groupby("dealer name")["oc approved"]
            .sum()
            .reset_index()
            .sort_values(
                by="oc approved",
                ascending=False
            )
            .head(10)
        )

        return {
            "type": "bar",
            "x": "dealer name",
            "y": "oc approved",
            "title": "Dealer-wise Warranty Cost",
            "data": result_df
        }

    # DEFAULT
    else:

        result_df = (
            df.groupby("failure category")["quantity"]
            .sum()
            .reset_index()
        )

        return {
            "type": "bar",
            "x": "failure category",
            "y": "quantity",
            "title": "Failure Category Analysis",
            "data": result_df
        }