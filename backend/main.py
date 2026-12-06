from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

profile = {
    "heroTitle": "lcy❤❤xx（来自后端）",
    "heroSubtitle": "我们的点点滴滴",
    "featuredWork": {
        "kicker": "我们的往事",
        "title": "来看看我们的往事",
        "copy": "拼音和情绪，挖掘中文里的细节",
        "linkLabel": "打开作品",
  },
    "identity": {
        "motto": "已识乾坤大，尤怜草木青",
        "learning": "零到全栈",
    },
}
class AnalyzeRequest(BaseModel):
    text: str



@app.get("/api/profile")
def get_profile():
    return profile

@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):
    return {
        "text": req.text,
        "score": 0.5,
        "label": "偏平静",
        "pinyin": "（模块 6 再说）",
    }
