import os, boto3
from botocore.exceptions import ClientError

def _pk(tenant_id, user_id, session_id):
    return f"{tenant_id}#{user_id}#{session_id}"

def ensure_table():
    table = os.getenv("DDB_TABLE","agent_core_rag_sessions")
    region = os.getenv("AWS_REGION","us-west-2")
    ddb = boto3.client("dynamodb", region_name=region)
    try:
        ddb.describe_table(TableName=table)
        return
    except ClientError as e:
        if e.response["Error"]["Code"] != "ResourceNotFoundException":
            return
    ddb.create_table(
        TableName=table,
        AttributeDefinitions=[{"AttributeName":"pk","AttributeType":"S"}],
        KeySchema=[{"AttributeName":"pk","KeyType":"HASH"}],
        BillingMode="PAY_PER_REQUEST"
    )
    waiter = boto3.client("dynamodb", region_name=region).get_waiter("table_exists")
    waiter.wait(TableName=table)

def get_messages(tenant_id, user_id, session_id, limit=8):
    table = os.getenv("DDB_TABLE","agent_core_rag_sessions")
    region = os.getenv("AWS_REGION","us-west-2")
    ddb = boto3.client("dynamodb", region_name=region)
    try:
        r = ddb.get_item(TableName=table, Key={"pk":{"S":_pk(tenant_id,user_id,session_id)}})
        items = r.get("Item",{}).get("messages",{}).get("L",[])
        out = []
        for m in items[-limit:]:
            v = m["M"]
            out.append({"role": v["role"]["S"], "content": v["content"]["S"]})
        return out
    except Exception:
        return []

def put_messages(tenant_id, user_id, session_id, messages):
    table = os.getenv("DDB_TABLE","agent_core_rag_sessions")
    region = os.getenv("AWS_REGION","us-west-2")
    ddb = boto3.client("dynamodb", region_name=region)
    try:
        payload = {"L":[{"M":{"role":{"S":m["role"]},"content":{"S":m["content"]}}} for m in messages]}
        ddb.put_item(TableName=table, Item={"pk":{"S":_pk(tenant_id,user_id,session_id)},"messages":payload})
    except Exception:
        pass
