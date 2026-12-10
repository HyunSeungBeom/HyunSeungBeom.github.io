"""개발뉴스 자동 글 설정값"""

import re
from datetime import timedelta, timezone

KST = timezone(timedelta(hours=9))

# 후보 저장소와 순위
MAX_CANDIDATES = 120
MAX_FORK_PAGES = 10  # fork 목록을 100개씩 최대 10쪽까지 센다
TOP_N = 5
WHY_N = 3
WATCH_DAYS = 14  # 최근 며칠 동안 순위권에 든 저장소를 다시 후보로 넣는다
WATCH_TOP = 20

# 검색 API로 후보를 보충할 때 쓰는 토픽
SEARCH_TOPICS = ["llm", "ai-agents", "agents", "mcp", "rag", "claude-code", "ai"]

# 기사 수
GEEKNEWS_N = 3
HN_N = 3

# AI 도구로 볼 저장소 토픽
AI_TOPICS = {
    "ai", "artificial-intelligence", "generative-ai", "genai",
    "llm", "llms", "large-language-models", "llm-inference", "local-llm",
    "agent", "agents", "ai-agent", "ai-agents", "agentic", "agentic-ai",
    "agentic-workflow", "multi-agent", "coding-agent", "ai-coding", "vibe-coding",
    "mcp", "mcp-server", "model-context-protocol", "rag",
    "gpt", "chatgpt", "openai", "claude", "claude-code", "anthropic", "codex",
    "gemini", "ollama", "langchain", "deepseek", "qwen", "llama", "llamacpp", "gguf", "vllm",
    "diffusion", "stable-diffusion", "machine-learning", "deep-learning",
    "inference", "copilot", "chatbot", "ai-memory", "transformers", "nlp",
    "computer-vision", "speech-recognition", "text-to-speech", "tts",
}

# 토픽으로 못 가렸을 때 이름과 설명에서 찾는 말 ('agent' 하나만으로는 AI로 보지 않는다)
AI_KEYWORDS = re.compile(
    r"\b(?:ai|llms?|agentic|ai[- ]agents?|coding[- ]agents?|gpt|chatgpt|claude|gemini|mcp|rag"
    r"|inference|diffusion|copilot|chatbots?|openai|anthropic|ollama|deepseek|qwen|llama"
    r"|embeddings?|vibe[- ]coding|machine[- ]learning|deep[- ]learning|neural|genai|generative)\b",
    re.IGNORECASE,
)

# 요약 모델 선호 순서. Groq가 은퇴시켜 목록에서 빠지면 다음 것을 쓴다
GROQ_MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]
