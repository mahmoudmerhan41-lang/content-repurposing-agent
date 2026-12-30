"""Repurpose one script into hooks, captions, thread, hashtags."""
from __future__ import annotations
import re

TOPICS={"ai":["#AI","#ArtificialIntelligence"],"agent":["#AIAgents","#AgenticAI"],
 "rag":["#RAG","#LLM"],"automation":["#Automation","#n8n"],"python":["#Python"],
 "chatbot":["#Chatbot","#WhatsAppBusiness"],"video":["#ContentCreator"]}
def sentences(text): return [s.strip() for s in re.split(r"[.!?\n]+",text) if len(s.split())>=4]
def hook(text):
    sents=sentences(text)
    if not sents: return ""
    def score(s):
        return (3 if re.search(r"\d",s) else 0)+(2 if "?" in s else 0)+min(len(s.split()),14)/14
    best=max(sents,key=score)
    return best if best.endswith(("?","!")) else best+"?"
def captions(text):
    h=hook(text); first=sentences(text)[0] if sentences(text) else ""
    return {"short":h,"question":f"{h} جرّبتها قبل كده؟","educational":f"معلومة سريعة: {first}"}
def thread(text,max_posts=5):
    return [f"{i}/{min(len(sentences(text)),max_posts)} {s}" for i,s in enumerate(sentences(text)[:max_posts],1)]
def hashtags(text):
    tags=[]
    for kw,vals in TOPICS.items():
        if kw in text.lower(): tags+=vals
    return list(dict.fromkeys(tags))[:6]
def repurpose(text):
    return {"hook":hook(text),"captions":captions(text),"thread":thread(text),"hashtags":hashtags(text)}

DEMO=("Most AI agent demos fail in production. "
      "In one benchmark, agents finished only 22 percent of real workflows. "
      "The fix is testing the full workflow, not the screenshot. "
      "Add RAG citations and a human handoff and reliability jumps.")
if __name__=="__main__":
    import json; print(json.dumps(repurpose(DEMO),indent=2,ensure_ascii=False))
