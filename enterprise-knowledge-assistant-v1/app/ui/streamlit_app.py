import requests
import streamlit as st


def show_request_error(label, exc):
    response = getattr(exc, "response", None)
    if response is None:
        st.error(f"{label}: {exc}. Check that the FastAPI backend is running at {API_URL}.")
        return

    try:
        body = response.json()
    except ValueError:
        body = response.text or "The server returned an empty error response."
    st.error(f"{label} (HTTP {response.status_code})")
    st.code(str(body), language="json" if isinstance(body, dict) else None)

st.set_page_config(page_title="Enterprise Knowledge Assistant", page_icon=":robot_face:", layout="wide")
#API_URL=st.secrets.get("API_URL", "http://localhost:8000")  # Default to localhost if not set in secrets
API_URL = st.sidebar.text_input("Backend API URL", "http://localhost:8000")
st.title("Enterprise Knowledge Assistant")
st.caption("Ask questions from uploaded PDF documents. " \
"Answers are grounded in retrieved document passages.")
st.subheader("1. Upload Knowledge Documents")

uploaded_files = st.file_uploader(
    "Choose PDF files",
    type=["pdf"],
    accept_multiple_files=True,)
if st.button("Upload and index documents",disabled=not uploaded_files): #enables it when at least one file has been uploaded and below code runs once the enabled button is clicked.
    for uploaded in uploaded_files:
        try:
            response=requests.post(
                f"{API_URL}/documents/upload",
                files={"file":(uploaded.name,uploaded.getvalue(),"application/pdf")},
                #It maps the key "file" to a tuple containing the uploaded file’s name, its contents as bytes, and its MIME type ("application/pdf"). This format is commonly used by HTTP clients such as requests to send a file in a multipart upload.
                timeout=120,
            )
            response.raise_for_status()  # Raise an exception for HTTP errors
            st.success(response.json())
        except requests.RequestException as e:
            show_request_error(f"Error uploading {uploaded.name}", e)
            #import traceback for full trace of exception
            # st.code(traceback.format_exc())
st.divider()
st.subheader("2. Ask Questions")
question=st.text_area("Enter your question here",placeholder="What is the leave approval process?",
                      height=100)
if st.button("Ask",disabled=not question.strip()):
    try:
        with st.spinner("Searching documents and generating an answer..."):
            response=requests.post(
                f"{API_URL}/query",
                json={"question":question},
                timeout=120,
            )
            response.raise_for_status()  # Raise an exception for HTTP errors
            result=response.json()
        st.markdown("### Answer")
        st.write(result["answer"])
        diagnostics = result.get("diagnostics", {})
        if diagnostics:
            with st.expander("Query diagnostics"):
                st.write(f"Retrieved chunks: {diagnostics.get('retrieved_chunks', 0)}")
                st.write(f"Relevance threshold: {diagnostics.get('relevance_threshold')}")
                st.write(f"Relevant enough to generate: {diagnostics.get('relevant')}")
                st.write(f"Relevance scores: {diagnostics.get('relevance_scores', [])}")
        citations=result.get("citations",[])
        if citations:
            st.markdown("### Retrieved sources")
            for item in citations:
                st.write(
                    f"- **{item['source']}***, page {item['page']}"
                    f"(relevance: {item['relevance_score']})"
                )
    except requests.RequestException as exc:
        show_request_error("Query failed", exc)
