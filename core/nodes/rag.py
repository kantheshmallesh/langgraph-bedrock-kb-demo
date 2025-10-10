import os, boto3
from core.state import GraphState

def rag(state: GraphState) -> GraphState:
    region = os.getenv("AWS_REGION","us-west-2")
    kb_id = os.getenv("BEDROCK_KB_ID","K4N7Q2Z9MX")
    fm_arn = os.getenv("BEDROCK_RAG_MODEL_ARN","arn:aws:bedrock:us-west-2::foundation-model/anthropic.claude-3-5-sonnet-20240620-v1:0")
    text = state.messages[-1].content if state.messages else ""
    client = boto3.client("bedrock-agent-runtime", region_name=region)
    resp = client.retrieve_and_generate(
        sessionId=state.session_id,
        input={"text": text},
        retrieveAndGenerateConfiguration={
            "type": "KNOWLEDGE_BASE",
            "knowledgeBaseConfiguration": {
                "knowledgeBaseId": kb_id,
                "modelArn": fm_arn,
                "retrievalConfiguration": {
                    "vectorSearchConfiguration": {"numberOfResults": 5}
                }
            }
        }
    )
    state.kb_answer = (resp.get("output") or {}).get("text")
    state.kb_refs = resp.get("citations") or []
    if state.kb_answer:
        state.append_assistant(state.kb_answer)
    else:
        state.append_assistant("No answer.")
    return state
