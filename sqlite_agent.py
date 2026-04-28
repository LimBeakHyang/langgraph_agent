from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# 데이터베이스 연결 및 SqliteSaver 초기화
conn = sqlite3.connect("memory.db", check_same_thread=False)
checkpointer = SqliteSaver(conn)

agent = create_agent(
    model=model,
    checkpointer=checkpointer
)

# 1. 첫 번째 대화: 이름 정보 제공
query1 = "내 이름은 철수야"
print(f"사용자: {query1}")

result = agent.invoke(
    {"messages": [{"role": "user", "content": query1}]},
    {"configurable": {"thread_id": "user_123"}}
)
print(f"Agent: {result['messages'][-1].content}")

# 2. 두 번째 대화: 기억력 테스트 (같은 thread_id 사용)
query2 = "내 이름이 뭐라고 했어?"
print(f"사용자: {query2}")

result = agent.invoke(
    {"messages": [{"role": "user", "content": query2}]},
    {"configurable": {"thread_id": "user_123"}}
)
print(f"Agent: {result['messages'][-1].content}")

# 3. 세 번째 대화: 다른 사용자로 설정 (다른 thread_id 사용)
query3 = "내 이름이 뭐라고 했어?"
print(f"사용자: {query3}")

result = agent.invoke(
    {"messages": [{"role": "user", "content": query3}]},
    {"configurable": {"thread_id": "user_789"}}
)
print(f"Agent: {result['messages'][-1].content}")