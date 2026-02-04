def verifier_agent(result: dict):
    if (
        isinstance(result, dict)
        and "age_prediction" in result
        and "gender_prediction" in result
    ):
        return {
            "status": "success",
            "verified": True,
            "result": result
        }

    return {
        "status": "failed",
        "verified": False,
        "reason": "Incomplete API responses"
    }
