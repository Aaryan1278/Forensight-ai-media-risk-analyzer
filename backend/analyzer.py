import traceback

def analyze_image(image_bytes):
    try:
        from metadata import metadata_check
        from risk_engine import calculate_risk
        from model_loader import predict, model_loaded
        
        metadata_score = metadata_check(image_bytes)
        ai_probability = predict(image_bytes)

        risk_level, confidence = calculate_risk(ai_probability, metadata_score)

        result = {
            "ai_probability": ai_probability,
            "metadata_score": metadata_score,
            "risk_level": risk_level,
            "confidence": confidence
        }

        if not model_loaded:
            # warn caller that predictions are not meaningful
            result["warning"] = "Model not trained or not loaded; results are neutral"
        
        return result
    except Exception as e:
        traceback.print_exc()
        return {
            "error": str(e),
            "ai_probability": 0,
            "metadata_score": 0,
            "risk_level": "ERROR",
            "confidence": 0
        }