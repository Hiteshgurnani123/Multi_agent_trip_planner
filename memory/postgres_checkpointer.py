from langgraph.checkpoint.postgres import PostgresSaver
from config.setting import DATABASE_URL


checkpointer_cm = PostgresSaver.from_conn_string(DATABASE_URL)
checkpointer = checkpointer_cm.__enter__()

checkpointer.setup()
    


