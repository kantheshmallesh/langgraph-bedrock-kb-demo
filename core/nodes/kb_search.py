from __future__ import annotations
import os, boto3
from core.state import GraphState

def kb_search(state: GraphState) -> GraphState:
    query = state.messages[-1].content if state.messages else ""
    kb_id = os.getenv("BEDROCK_KB_ID")
    fm_arn = os.getenv("BEDROCK_RAG_MODEL_ARN")
    region = os.getenv("AWS_REGION", "us-west-2")

    if kb_id and fm_arn:
        client = boto3.client("bedrock-agent-runtime", region_name=region)
        resp = client.retrieve_and_generate(
            sessionId=state.session_id,
            input={"text": query},
            retrieveAndGenerateConfiguration={
                "type": "KNOWLEDGE_BASE",
                "knowledgeBaseConfiguration": {
                    "knowledgeBaseId": kb_id,
                    "modelArn": fm_arn,
                    "retrievalConfiguration": {
                        "vectorSearchConfiguration": {"numberOfResults": 5}
                    }
                },
            },
        )
        state.kb_answer = resp.get("output", {}).get("text")
        state.kb_refs = resp.get("citations", [])
    else:
        state.kb_answer = "KB env vars not set; returning a placeholder answer."
        state.kb_refs = []

    if "record" in query.lower():
        state.next_action = "fetch"
    else:
        state.next_action = "end"
    return state
