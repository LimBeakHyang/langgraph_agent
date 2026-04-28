# LangGraph Memory Agent Practice

LangGraph와 LangChain을 활용하여 대화 내용을 기억하는 AI Agent를 실습하는 프로젝트입니다.

이 프로젝트에서는 다음 기능을 학습합니다.

- InMemory 기반 대화 기억
- SQLite 기반 대화 기억 저장
- thread_id를 활용한 사용자별 대화 분리
- SummarizationMiddleware를 활용한 장기 대화 요약
- Gemini 또는 OpenAI 모델 연동

---

## 1. 프로젝트 구조

```text
langgraph_agent/
├── .venv/
├── .env
├── .gitignore
├── README.md
├── requirements.txt
├── langgraph_agent.py
├── in_memory_agent.py
├── sqlite_agent.py
├── summarization_agent.py
└── memory.db
2. 가상환경 생성

Python 3.11 또는 3.12 사용을 권장합니다.

py -3.11 -m venv .venv

가상환경 실행:

.venv\Scripts\activate
3. 패키지 설치
python -m pip install --upgrade pip
pip install -r requirements.txt

requirements.txt가 없다면 아래 명령어로 직접 설치합니다.

pip install langchain langgraph langchain-google-genai langchain-openai python-dotenv langgraph-checkpoint-sqlite
4. 환경변수 설정

프로젝트 루트에 .env 파일을 생성합니다.

Gemini 사용 시:

GOOGLE_API_KEY=본인_GEMINI_API_KEY

OpenAI 사용 시:

OPENAI_API_KEY=본인_OPENAI_API_KEY

5. 실행 방법
InMemory Agent 실행
python in_memory_agent.py

InMemory 방식은 프로그램이 종료되면 기억이 사라집니다.

SQLite Agent 실행
python sqlite_agent.py

SQLite 방식은 memory.db 파일에 대화 상태가 저장됩니다.

프로그램을 종료했다가 다시 실행해도 같은 thread_id를 사용하면 이전 대화 상태를 이어갈 수 있습니다.

Summarization Agent 실행
python summarization_agent.py

대화가 길어질 경우 이전 메시지를 요약하여 저장합니다.

6. 핵심 개념
thread_id
{"configurable": {"thread_id": "user_123"}}

thread_id는 사용자 또는 대화 세션을 구분하는 값입니다.

예를 들어:

user_123: 첫 번째 사용자
user_789: 두 번째 사용자

서로 다른 thread_id는 서로 다른 기억을 가집니다.

