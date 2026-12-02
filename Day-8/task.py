"""Day 8: local demonstration of the common channel adapter."""
from agents import IncomingMessage,handle_incoming
class DemoAssistant:
    def reply(self,message,session_id): return f"RentVerse received: {message} [{session_id}]"
def main():
    agent=DemoAssistant()
    samples=[IncomingMessage("telegram","demo-1","I need a bike in Rajahmundry"),IncomingMessage("instagram","demo-2","నాకు స్కూటర్ కావాలి"),IncomingMessage("website","demo-3","Show commercial vehicles")]
    for event in samples: print(handle_incoming(event,agent))
if __name__=="__main__": main()
