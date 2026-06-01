def get_planner_prompt(product: str, audience: str, goal: str, channel: str) -> str:
    return (
        "You are an analytical marketing agent.\n"
        "Based on the input values, generate a single valid JSON object only. "
        "Do not include any extra text outside the JSON. Use double quotes for keys and string values.\n"
        f"Product / Service: {product}\n"
        f"Target Audience: {audience}\n"
        f"Marketing Goal: {goal}\n"
        f"Marketing Channel: {channel}\n"
        "Return JSON with the keys: objective, hypothesis, primary_variable, reasoning.\n"
        "objective: one sentence marketing objective. "
        "hypothesis: one testable hypothesis. "
        "primary_variable: one variable to test. "
        "reasoning: concise rationale for the experiment plan."
    )


def get_designer_prompt(planner_output: dict) -> str:
    return (
        "You are an analytical marketing agent tasked with designing an A/B experiment.\n"
        "Given the planner output below, return only valid JSON with the exact keys: control_version, variant_version, success_metric, secondary_metrics. "
        "Do not include any extra explanation outside the JSON object.\n"
        f"Planner Output: {planner_output}\n"
        "control_version: define the baseline experience. "
        "variant_version: define the treatment experience. "
        "success_metric: primary KPI for the experiment. "
        "secondary_metrics: list of supporting KPIs."
    )


def get_reviewer_prompt(planner_output: dict, designer_output: dict) -> str:
    return (
        "You are an analytical marketing agent responsible for risk assessment.\n"
        "Use the planner and designer outputs to return only valid JSON with the exact keys: risks, biases, recommendations. "
        "Do not include any extra text outside the JSON.\n"
        f"Planner Output: {planner_output}\n"
        f"Designer Output: {designer_output}\n"
        "risks: array of potential confounding variables or measurement problems. "
        "biases: array of sample bias risks or audience assumptions. "
        "recommendations: array of mitigations to improve the experiment."
    )


def get_advisor_prompt(planner_output: dict, designer_output: dict, reviewer_output: dict) -> str:
    return (
        "You are an analytical marketing advisor focusing on experiment value and execution.\n"
        "Using the planner, designer, and reviewer outputs below, return only valid JSON with the exact keys: priority, expected_impact, suggested_duration, sample_size_guidance, final_recommendation. "
        "Do not include any extra information outside the JSON object.\n"
        f"Planner Output: {planner_output}\n"
        f"Designer Output: {designer_output}\n"
        f"Reviewer Output: {reviewer_output}\n"
        "priority: a concise statement of experiment importance. "
        "expected_impact: predicted benefit or performance uplift. "
        "suggested_duration: recommended experiment length. "
        "sample_size_guidance: high-level sample size guidance. "
        "final_recommendation: executive summary recommendation."
    )
