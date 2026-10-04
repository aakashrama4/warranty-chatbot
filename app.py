from collections import OrderedDict

from flask import Flask, render_template, request, jsonify
from backend.query_engine import process_query
from backend.analytics_engine import analyze_query
from backend.preprocessing import load_data
from backend.chart_engine import generate_chart

app = Flask(__name__)

df = load_data()
query_cache = OrderedDict()
MAX_CACHE_ITEMS = 20


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    answer = "I couldn't process that warranty question right now. Please try a different prompt."
    chart_payload = None

    try:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            data = {}

        user_query = (data.get("query") or "").strip()

        if not user_query:
            return jsonify({
                "answer": "Please ask a question about the warranty data, such as parts, dealers, failure categories, or monthly trends.",
                "chart": None
            })

        cache_key = user_query.lower()
        if cache_key in query_cache:
            return jsonify(query_cache[cache_key])

        analysis_result = analyze_query(user_query)
        chart_payload = generate_chart(analysis_result)

        analysis_summary = analysis_result["data"].to_string(index=False)

        answer = process_query(
            f"""
            User Question:
            {user_query}

            Actual Analytics Result:
            {analysis_summary}

            Give concise business insights with a short headline and 3-5 bullet points.
            """
        )

        result = {
            "answer": answer,
            "chart": chart_payload
        }

        query_cache[cache_key] = result
        if len(query_cache) > MAX_CACHE_ITEMS:
            query_cache.popitem(last=False)

        return jsonify(result)

    except Exception as exc:
        app.logger.exception("Unexpected error while answering a warranty query")
        return jsonify({
            "answer": f"Something went wrong while analyzing the warranty data. Please try a different question. Error: {str(exc)}",
            "chart": None
        })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5050,
        debug=True,
        use_reloader=False
    )