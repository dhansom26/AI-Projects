import streamlit as st
import requests


st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔎"
)

st.title(
    "Multi-Agent Research Assistant"
)

st.caption(
    "Research → Competitor Analysis "
    "→ Validation → Report"
)


api_url = st.sidebar.text_input(
    "API URL",
    "http://localhost:8000"
)


topic = st.text_area(
    "Research Topic",
    "Digital banking platforms for regional "
    "banks in the United States"
)


competitors = st.text_input(
    "Competitors (comma-separated)",
    "Temenos, FIS, Jack Henry"
)


if st.button(
    "Generate Research Brief",
    type="primary"
):

    names = [
        name.strip()
        for name in competitors.split(",")
        if name.strip()
    ]

    try:

        with st.spinner(
            "Agents are researching and "
            "validating evidence..."
        ):

            response = requests.post(

                f"{api_url.rstrip('/')}/research",

                json={
                    "topic": topic,
                    "competitors": names
                },

                timeout=240
            )

            response.raise_for_status()

        result = response.json()

        st.subheader(
            "Research Report"
        )

        st.markdown(
            result["report"]
        )

        with st.expander(
            "Evidence Validation Details"
        ):

            st.write(
                result.get("validation", "")
            )

            st.write(
                "Research rounds:",
                result.get("research_rounds")
            )

    except requests.RequestException as exc:

        error_response = getattr(exc, "response", None)
        if error_response is not None:
            st.error(
                f"API request failed (HTTP {error_response.status_code})"
            )
            try:
                error_details = error_response.json()
            except ValueError:
                error_details = error_response.text or str(exc)
            st.code(
                str(error_details),
                language="json" if isinstance(error_details, dict) else None,
            )
        else:
            st.error(
                f"Could not reach the API at {api_url}: {exc}"
            )
