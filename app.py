import os
import streamlit as st
import pandas as pd
from agents.designer_agent import run_designer
from agents.planner_agent import run_planner
from agents.reviewer_agent import run_reviewer
from agents.advisor_agent import run_advisor
from services.llm_service import NvidiaMistralClient


def _local_css() -> None:
    css = """
    <style>
    .card {padding:16px;border-radius:8px;border:1px solid rgba(255,255,255,0.06);background-color:rgba(255,255,255,0.01);margin-bottom:16px}
    .muted {color: #9aa0a6; font-size:0.9em}
    .kpi {font-size:1.05em;font-weight:600}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


def _kv_rows(mapping: dict) -> pd.DataFrame:
    return pd.DataFrame([{"Key": k, "Value": v} for k, v in mapping.items()])


def main() -> None:
    st.set_page_config(page_title="Marketing Experiment Designer", layout="wide")
    st.title("Marketing Experiment Designer")
    _local_css()

    with st.sidebar.form("experiment_form"):
        st.header("Marketing Experiment Inputs")
        product = st.text_input("Product / Service", "Online Coding Bootcamp")
        audience = st.text_input("Target Audience", "College Students")
        goal = st.text_input("Marketing Goal", "Increase Signups")
        channel = st.selectbox(
            "Marketing Channel",
            ["Email Campaign", "Social Media", "Search Ads", "Content Marketing", "Webinar"]
        )
        submit_button = st.form_submit_button("Generate Experiment")

    if submit_button:
        try:
            with st.spinner("Connecting to the analytical engine..."):
                llm_client = NvidiaMistralClient()

            with st.spinner("Running Experiment Planner..."):
                planner_output = run_planner(product, audience, goal, channel, llm_client=llm_client)

            with st.spinner("Running Test Designer..."):
                designer_output = run_designer(planner_output, llm_client=llm_client)

            with st.spinner("Running Risk Reviewer..."):
                reviewer_output = run_reviewer(planner_output, designer_output, llm_client=llm_client)

            with st.spinner("Running Marketing Advisor..."):
                advisor_output = run_advisor(planner_output, designer_output, reviewer_output, llm_client=llm_client)

            st.header("Experiment Planner Output")
            with st.expander("Planner narrative and reasoning", expanded=True):
                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.subheader("Objective")
                    st.write(planner_output.get("objective", ""))
                    st.markdown("**Hypothesis**")
                    st.write(planner_output.get("hypothesis", ""))
                    st.markdown("**Reasoning**")
                    st.write(planner_output.get("reasoning", ""))
                    st.markdown('</div>', unsafe_allow_html=True)
                with col_b:
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.markdown("**Quick Facts**")
                    st.markdown(f"<div class='muted'>Primary Variable</div><div class='kpi'>{planner_output.get('primary_variable','')}</div>", unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)

            st.header("A/B Test Design")
            with st.expander("Designed experiment details", expanded=True):
                control = designer_output.get("control_version", "")
                variant = designer_output.get("variant_version", "")
                success_metric = designer_output.get("success_metric", "")
                secondary = designer_output.get("secondary_metrics", []) or []

                st.markdown('<div class="card">', unsafe_allow_html=True)
                left, right = st.columns(2)
                with left:
                    st.subheader("Control (Baseline)")
                    st.write(control)
                with right:
                    st.subheader("Variant (Treatment)")
                    st.write(variant)

                st.markdown("**Primary KPI**")
                st.write(f"- {success_metric}")
                if secondary:
                    st.markdown("**Secondary Metrics**")
                    st.table(pd.DataFrame({"Metric": secondary}))
                st.markdown('</div>', unsafe_allow_html=True)

            st.header("Risk Assessment")
            with st.expander("Risks, biases, and mitigation recommendations", expanded=True):
                risks = reviewer_output.get("risks", []) or []
                biases = reviewer_output.get("biases", []) or []
                recs = reviewer_output.get("recommendations", []) or []

                if risks:
                    for r in risks:
                        st.warning(r)
                else:
                    st.success("No major risks identified.")

                if biases:
                    st.info("Potential biases:\n" + "\n".join(biases))

                if recs:
                    st.markdown("**Recommendations**")
                    for rec in recs:
                        st.write(f"- {rec}")

            st.header("Final Marketing Recommendation")
            with st.expander("Executive summary and advisor guidance", expanded=True):
                priority = advisor_output.get("priority", "")
                impact = advisor_output.get("expected_impact", "")
                duration = advisor_output.get("suggested_duration", "")
                sample = advisor_output.get("sample_size_guidance", "")
                final = advisor_output.get("final_recommendation", "")

                st.markdown('<div class="card">', unsafe_allow_html=True)
                top_cols = st.columns(3)
                top_cols[0].metric("Priority", priority)
                top_cols[1].metric("Expected Impact", impact)
                top_cols[2].metric("Duration", duration)

                st.markdown("**Sample Size Guidance**")
                st.write(sample)

                st.markdown("**Final Recommendation**")
                st.write(final)
                st.markdown('</div>', unsafe_allow_html=True)

        except Exception as error:
            st.error(f"An error occurred while building the experiment: {error}")

    else:
        st.info("Fill out the sidebar form and click Generate Experiment to build the AI-assisted marketing plan.")

    st.markdown("---")
    st.caption("Built for university-level marketing analytics education with a lightweight AI-assisted experiment design workflow.")


if __name__ == "__main__":
    main()
