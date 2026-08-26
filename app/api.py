import time
from flask import Flask, jsonify, request
from app.config import MODEL_PATH
from app.logging_config import configure_logging
from app.model import load_model, predict
from app.monitoring import PerformanceMonitor

def create_app():
    app = Flask(__name__)
    logger = configure_logging()
    monitor = PerformanceMonitor()

    model = load_model(MODEL_PATH)

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/metrics")
    def metrics():
        return jsonify(monitor.snapshot())

    @app.post("/predict")
    def prediction():
        start = time.perf_counter()
        error = False
        try:
            date = request.args.get("date")
            duration = request.args.get("duration", "1")
            country = request.args.get("country")

            if not date:
                return jsonify({"error": "date is required"}), 400

            result = predict(
                model=model,
                date=date,
                duration=int(duration),
                country=country,
            )

            logger.info(
                "prediction date=%s duration=%s country=%s rows=%s",
                date, duration, country or "ALL", len(result)
            )
            return jsonify(result.to_dict(orient="records"))
        except (ValueError, TypeError) as exc:
            error = True
            logger.error("prediction_error=%s", exc)
            return jsonify({"error": str(exc)}), 400
        except Exception as exc:
            error = True
            logger.exception("unexpected_error=%s", exc)
            return jsonify({"error": "internal server error"}), 500
        finally:
            monitor.observe((time.perf_counter() - start) * 1000, error)

    return app
