import time

metrics = {
    "total_requests": 0,
    "total_latency_ms": 0.0,
    "estimated_total_cost_usd": 0.0,
    "request_history": []
}


def record_request(endpoint, latency_ms, estimated_cost_usd=0.0):
    metrics["total_requests"] += 1
    metrics["total_latency_ms"] += latency_ms
    metrics["estimated_total_cost_usd"] += estimated_cost_usd

    metrics["request_history"].append({
        "endpoint": endpoint,
        "latency_ms": round(latency_ms, 2),
        "estimated_cost_usd": round(estimated_cost_usd, 6),
        "timestamp": time.time()
    })


def get_metrics():
    count = metrics["total_requests"]

    average_latency = (
        metrics["total_latency_ms"] / count if count else 0
    )

    return {
        "total_requests": count,
        "average_latency_ms": round(average_latency, 2),
        "estimated_total_cost_usd": round(
            metrics["estimated_total_cost_usd"], 6
        ),
        "request_history": metrics["request_history"]
    }
