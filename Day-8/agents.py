"""Day 8: channel-neutral RentVerse message interface."""
from dataclasses import dataclass
from typing import Protocol
@dataclass
class IncomingMessage:
    channel:str
    sender_id:str
    text:str
@dataclass
class OutgoingMessage:
    channel:str
    recipient_id:str
    text:str
class Assistant(Protocol):
    def reply(self,message:str,session_id:str)->str: ...
def handle_incoming(event:IncomingMessage,assistant:Assistant)->OutgoingMessage:
    if not event.text.strip(): raise ValueError("Incoming message is empty.")
    if event.channel not in {"telegram","instagram","website"}: raise ValueError("Unsupported channel.")
    response=assistant.reply(event.text,session_id=f"{event.channel}:{event.sender_id}")
    return OutgoingMessage(event.channel,event.sender_id,response)
