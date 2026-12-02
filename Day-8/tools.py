"""Day 8: parse provider payloads into the shared message format."""
from agents import IncomingMessage

def telegram_event(update:dict)->IncomingMessage:
    msg=update.get("message") or update.get("edited_message") or {}
    sender=msg.get("from") or {}; chat=msg.get("chat") or {}
    return IncomingMessage("telegram",str(chat.get("id") or sender.get("id") or ""),str(msg.get("text") or ""))

def instagram_events(payload:dict)->list[IncomingMessage]:
    events=[]
    for entry in payload.get("entry",[]):
        for item in entry.get("messaging",[]):
            sender=item.get("sender") or {}; msg=item.get("message") or {}
            if msg.get("text"): events.append(IncomingMessage("instagram",str(sender.get("id","")),str(msg["text"])))
    return events

def website_event(payload:dict)->IncomingMessage:
    return IncomingMessage("website",str(payload.get("sender_id","")),str(payload.get("text","")))
